import streamlit as st

import torch
import torch.nn as nn
import torch.nn.functional as F

import numpy as np

from torchvision import models, transforms

from PIL import Image, UnidentifiedImageError

from pathlib import Path

from hashlib import sha256

from threading import RLock

from disease_info import DISEASE_INFO


# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="PlantCare AI",
    page_icon="🌿",
    layout="centered"
)


# ==========================================================
# 2. LOAD TRAINED EFFICIENTNET-B0 MODEL
# ==========================================================

@st.cache_resource
def load_plant_model():

    model_path = (
        Path(__file__).parent
        / "saved_models"
        / "efficientnet_b0_plant_disease.pth"
    )

    device = torch.device(
        "cuda" if torch.cuda.is_available()
        else "cpu"
    )

    checkpoint = torch.load(
        model_path,
        map_location=device,
        weights_only=True
    )

    # Load EfficientNet-B0 architecture
    model = models.efficientnet_b0(
        weights=None
    )

    # Retrieve classifier input features
    num_features = (
        model.classifier[1].in_features
    )

    # Replace classifier with trained number of classes
    model.classifier[1] = nn.Linear(
        num_features,
        checkpoint["num_classes"]
    )

    # Load trained model weights
    model.load_state_dict(
        checkpoint["model_state_dict"]
    )

    # Move model to selected device
    model = model.to(device)

    # Set evaluation mode
    model.eval()

    # Lock protects the shared cached model
    # during simultaneous Streamlit requests.
    model_lock = RLock()

    return (
        model,
        checkpoint["class_names"],
        device,
        model_lock
    )


# ==========================================================
# 3. IMAGE PREPROCESSING
# ==========================================================

image_transform = transforms.Compose([

    transforms.Resize((224, 224)),

    transforms.ToTensor(),

    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )

])


# ==========================================================
# 4. DISEASE PREDICTION
# ==========================================================

def predict_disease(
    image,
    model,
    class_names,
    device,
    model_lock
):

    # Convert image to RGB
    image = image.convert("RGB")

    # Apply trained preprocessing pipeline
    image_tensor = image_transform(image)

    # Add batch dimension
    image_tensor = image_tensor.unsqueeze(0)

    # Move input to model device
    image_tensor = image_tensor.to(device)

    # Ordinary prediction does not require gradients
    with model_lock:

        with torch.inference_mode():

            outputs = model(image_tensor)

            probabilities = torch.softmax(
                outputs,
                dim=1
            )

            confidence, predicted_class = torch.max(
                probabilities,
                dim=1
            )

    predicted_index = predicted_class.item()

    predicted_label = class_names[
        predicted_index
    ]

    confidence_score = (
        confidence.item() * 100
    )

    return (
        predicted_label,
        confidence_score,
        predicted_index
    )


# ==========================================================
# 5. GRAD-CAM HEATMAP GENERATION
# ==========================================================

def generate_gradcam(
    image,
    model,
    device,
    model_lock,
    class_idx=None
):

    """
    Generate a Grad-CAM heatmap for EfficientNet-B0.

    The final convolutional feature block is used to
    calculate class-specific activation maps.
    """

    # Apply the same preprocessing used during prediction
    image = image.convert("RGB")

    image_tensor = image_transform(image)

    image_tensor = image_tensor.unsqueeze(0)

    image_tensor = image_tensor.to(device)

    # Final convolutional feature block
    target_layer = model.features[-1]

    captured = {}

    # Forward hook to capture feature activations
    def forward_hook(module, inputs, output):

        captured["activations"] = output

    with model_lock:

        model.eval()

        # Register temporary forward hook
        hook = target_layer.register_forward_hook(
            forward_hook
        )

        try:

            # Grad-CAM requires gradient tracking.
            # Do not use torch.inference_mode() here.
            with torch.enable_grad():

                image_tensor = (
                    image_tensor.detach()
                    .requires_grad_(True)
                )

                # Forward pass
                outputs = model(image_tensor)

                # Use predicted class if none is supplied
                if class_idx is None:

                    class_idx = (
                        outputs.argmax(dim=1).item()
                    )

                # Target class score before softmax
                target_score = outputs[
                    0, class_idx
                ]

                # Captured convolutional activations
                activations = captured[
                    "activations"
                ]

                # Calculate gradients of the target
                # score with respect to activations.
                gradients = torch.autograd.grad(
                    outputs=target_score,
                    inputs=activations
                )[0]

                # Global average pooling of gradients
                weights = gradients.mean(
                    dim=(2, 3),
                    keepdim=True
                )

                # Weighted combination of activations
                cam = torch.sum(
                    weights * activations,
                    dim=1,
                    keepdim=True
                )

                # Retain positive contributions
                cam = F.relu(cam)

                # Resize to model input dimensions
                cam = F.interpolate(
                    cam,
                    size=image_tensor.shape[2:],
                    mode="bilinear",
                    align_corners=False
                )

                # Remove batch and channel dimensions
                cam = cam.squeeze()

                # Normalize heatmap between 0 and 1
                cam_min = cam.min()
                cam_max = cam.max()

                cam = (
                    (cam - cam_min)
                    /
                    (cam_max - cam_min + 1e-8)
                )

                # Convert to NumPy array
                heatmap = (
                    cam.detach()
                    .cpu()
                    .numpy()
                )

        finally:

            # Remove hook even if an error occurs.
            # Prevents duplicate hooks on reruns.
            hook.remove()

            captured.clear()

    return heatmap


# ==========================================================
# 6. APPLY COLOR MAP TO GRAD-CAM HEATMAP
# ==========================================================

def apply_heatmap_colormap(heatmap):

    """
    Convert a normalized Grad-CAM heatmap into a
    colored RGB heatmap using a jet-style colormap.
    """

    heatmap = np.asarray(
        heatmap,
        dtype=np.float32
    )

    heatmap = np.clip(
        heatmap,
        0.0,
        1.0
    )

    # Jet-style color map
    red = np.clip(
        1.5 - np.abs(4.0 * heatmap - 3.0),
        0.0,
        1.0
    )

    green = np.clip(
        1.5 - np.abs(4.0 * heatmap - 2.0),
        0.0,
        1.0
    )

    blue = np.clip(
        1.5 - np.abs(4.0 * heatmap - 1.0),
        0.0,
        1.0
    )

    # Combine RGB channels
    colored_heatmap = np.stack(
        [red, green, blue],
        axis=-1
    )

    # Convert to standard image format
    colored_heatmap = (
        colored_heatmap * 255
    ).astype(np.uint8)

    return colored_heatmap


# ==========================================================
# 7. CREATE GRAD-CAM VISUALIZATIONS
# ==========================================================

def create_gradcam_visualization(
    image,
    heatmap,
    alpha=0.45
):

    """
    Create original, colored heatmap and overlay images.
    """

    # Match model input dimensions
    original_image = (
        image.convert("RGB")
        .resize((224, 224))
    )

    # Apply color map
    colored_heatmap = (
        apply_heatmap_colormap(heatmap)
    )

    # Convert heatmap into PIL image
    heatmap_image = Image.fromarray(
        colored_heatmap
    )

    # Overlay heatmap on original image
    overlay_image = Image.blend(
        original_image,
        heatmap_image,
        alpha=alpha
    )

    return (
        original_image,
        heatmap_image,
        overlay_image
    )


# ==========================================================
# 8. APPLICATION HEADER
# ==========================================================

st.markdown(
    """
    <h1 style="text-align: center;">
        🌿 PlantCare AI
    </h1>

    <p style="
        text-align: center;
        font-size: 17px;
        opacity: 0.8;
    ">
        Understand your plants.
        Protect their health.
    </p>
    """,
    unsafe_allow_html=True
)


# ==========================================================
# 9. INTRODUCTION
# ==========================================================

st.divider()

st.subheader(
    "What's happening to your plant?"
)

st.write(
    "Discover possible plant diseases by "
    "uploading a clear photograph of a leaf."
)

st.write(
    "Get easy-to-understand information "
    "and practical next steps for caring "
    "for your plant."
)

st.caption(
    "Powered by EfficientNet-B0 and "
    "explainable artificial intelligence."
)


# ==========================================================
# 10. SUPPORTED PLANTS
# ==========================================================

st.markdown(
    "### Plants we currently support"
)

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown(
        "🍅 **Tomato**"
    )

with col2:

    st.markdown(
        "🥔 **Potato**"
    )

with col3:

    st.markdown(
        "🫑 **Bell Pepper**"
    )


# ==========================================================
# 11. IMAGE INPUT
# ==========================================================

st.divider()

st.subheader(
    "Identify your plant's condition"
)

uploaded_file = st.file_uploader(
    "Upload a leaf photograph",
    type=["jpg", "jpeg", "png"],
    help=(
        "Choose a clear image "
        "showing the leaf."
    )
)


# ==========================================================
# 12. USER GUIDANCE
# ==========================================================

st.info(
    """
    **Tips for better results**

    - Photograph one leaf at a time.
    - Use natural lighting.
    - Keep the affected area in focus.
    - Avoid blurry or heavily shadowed images.
    - Capture the entire affected leaf if possible.
    """
)


# ==========================================================
# 13. SESSION STATE INITIALIZATION
# ==========================================================

if "prediction_result" not in st.session_state:

    st.session_state.prediction_result = None


if "current_image_id" not in st.session_state:

    st.session_state.current_image_id = None


# ==========================================================
# 14. IMAGE PREVIEW AND PREDICTION
# ==========================================================

if uploaded_file is not None:

    # Generate unique identifier from image content
    image_id = sha256(
        uploaded_file.getvalue()
    ).hexdigest()

    # Reset prediction if a new image is uploaded
    if (
        st.session_state.current_image_id
        != image_id
    ):

        st.session_state.current_image_id = (
            image_id
        )

        st.session_state.prediction_result = (
            None
        )


    # ------------------------------------------------------
    # OPEN AND DISPLAY UPLOADED IMAGE
    # ------------------------------------------------------

    try:

        uploaded_file.seek(0)

        image = Image.open(
            uploaded_file
        ).convert("RGB")

        st.image(
            image,
            caption="Your uploaded plant image",
            width=350
        )

    except (
        UnidentifiedImageError,
        OSError
    ):

        st.error(
            "We couldn't open this image. "
            "Please upload another clear "
            "JPG or PNG photograph."
        )

        st.stop()


    # ======================================================
    # 15. PREDICTION BUTTON
    # ======================================================

    if st.button(
        "🌿 Identify plant condition",
        type="primary",
        use_container_width=True
    ):

        try:

            with st.spinner(
                "Examining your plant leaf..."
            ):

                # Load trained model
                (
                    model,
                    class_names,
                    device,
                    model_lock
                ) = load_plant_model()


                # ------------------------------------------
                # DISEASE PREDICTION
                # ------------------------------------------

                (
                    predicted_label,
                    confidence_score,
                    predicted_index
                ) = predict_disease(

                    image=image,
                    model=model,
                    class_names=class_names,
                    device=device,
                    model_lock=model_lock
                )


                # ------------------------------------------
                # GRAD-CAM GENERATION
                # ------------------------------------------

                heatmap = generate_gradcam(

                    image=image,
                    model=model,
                    device=device,
                    model_lock=model_lock,
                    class_idx=predicted_index
                )


                # ------------------------------------------
                # CREATE VISUAL EXPLANATIONS
                # ------------------------------------------

                (
                    original_image,
                    heatmap_image,
                    overlay_image
                ) = create_gradcam_visualization(

                    image=image,
                    heatmap=heatmap,
                    alpha=0.45
                )


                # ------------------------------------------
                # STORE COMPLETE RESULT
                # ------------------------------------------

                st.session_state.prediction_result = {

                    "label": predicted_label,

                    "confidence": confidence_score,

                    "original_image": original_image,

                    "heatmap_image": heatmap_image,

                    "overlay_image": overlay_image

                }


        except Exception as error:

            st.session_state.prediction_result = (
                None
            )

            st.error(
                "We couldn't complete the analysis. "
                "Please try again."
            )

            # Technical details in VS Code terminal
            print(
                f"PlantCare analysis error: {error}"
            )


    # ======================================================
    # 16. DISPLAY PREDICTION RESULT
    # ======================================================

    if (
        st.session_state.prediction_result
        is not None
    ):

        result = (
            st.session_state.prediction_result
        )

        predicted_label = result["label"]

        confidence_score = result["confidence"]

        disease = DISEASE_INFO.get(
            predicted_label
        )


        # --------------------------------------------------
        # RESULT HEADER
        # --------------------------------------------------

        st.divider()

        st.success(
            "Analysis complete!"
        )

        st.subheader(
            "Your plant's result"
        )

        st.caption(
            "POSSIBLE CONDITION"
        )


        # --------------------------------------------------
        # HUMAN-READABLE CONDITION NAME
        # --------------------------------------------------

        if disease is not None:

            st.header(
                disease["name"]
            )

            st.markdown(
                f"🌱 **Plant:** "
                f"{disease['plant']}"
            )

        else:

            readable_label = (

                predicted_label

                .replace("___", " — ")

                .replace("__", " — ")

                .replace("_", " ")

            )

            st.header(
                readable_label
            )


        # ==================================================
        # 17. MODEL CONFIDENCE
        # ==================================================

        st.metric(

            label="Model confidence",

            value=f"{confidence_score:.2f}%"
        )

        st.progress(

            min(
                max(
                    confidence_score / 100,
                    0.0
                ),
                1.0
            )
        )

        st.caption(

            "This score reflects the model's "
            "preference among the supported "
            "classes. It does not confirm "
            "that the plant has this condition."
        )

        st.divider()


        # ==================================================
        # 18. GRAD-CAM EXPLAINABLE AI
        # ==================================================

        st.subheader(
            "🧠 Understand the AI's prediction"
        )

        st.write(

            "The following visualization uses "
            "Grad-CAM (Gradient-weighted Class "
            "Activation Mapping) to highlight "
            "image regions that contribute "
            "strongly to the model's prediction."
        )

        # Display original, heatmap and overlay
        cam_col1, cam_col2, cam_col3 = (
            st.columns(3)
        )

        with cam_col1:

            st.image(

                result["original_image"],

                caption="Original image",

                use_container_width=True
            )

        with cam_col2:

            st.image(

                result["heatmap_image"],

                caption="Grad-CAM heatmap",

                use_container_width=True
            )

        with cam_col3:

            st.image(

                result["overlay_image"],

                caption="Grad-CAM overlay",

                use_container_width=True
            )


        # --------------------------------------------------
        # COLOR INTERPRETATION
        # --------------------------------------------------

        st.markdown(
            "**How to interpret the heatmap**"
        )

        legend_col1, legend_col2, legend_col3 = (
            st.columns(3)
        )

        with legend_col1:

            st.markdown(
                "🔴 **High activation**"
            )

            st.caption(
                "Stronger positive contribution"
            )

        with legend_col2:

            st.markdown(
                "🟡 **Moderate activation**"
            )

            st.caption(
                "Intermediate contribution"
            )

        with legend_col3:

            st.markdown(
                "🔵 **Low activation**"
            )

            st.caption(
                "Weaker positive contribution"
            )


        st.info(

            "Grad-CAM helps visualize where "
            "the model focuses when predicting "
            "a condition. Highlighted regions "
            "are not necessarily diseased "
            "areas, and the heatmap does not "
            "confirm a diagnosis."
        )

        st.caption(

            "Explainability method: Grad-CAM | "
            "Architecture: EfficientNet-B0 | "
            "Visualization resolution: 224 × 224"
        )

        st.divider()


        # ==================================================
        # 19. USER-FRIENDLY DISEASE INFORMATION
        # ==================================================

        if disease is not None:


            # Understanding the condition

            st.subheader(
                "🌿 What this means"
            )

            st.write(
                disease["description"]
            )


            # Symptoms

            st.subheader(
                "🔍 Symptoms to look for"
            )

            for symptom in disease["symptoms"]:

                st.markdown(
                    f"- {symptom}"
                )


            # Recommended actions

            st.subheader(
                "🛡️ What you can do next"
            )

            for index, action in enumerate(

                disease["actions"],
                start=1

            ):

                st.markdown(
                    f"**{index}.** {action}"
                )


            # Prevention

            st.subheader(
                "🌱 How to protect your plant"
            )

            for tip in disease["prevention"]:

                st.markdown(
                    f"- {tip}"
                )


            # Diagnostic disclaimer

            st.warning(

                "This is an AI-assisted prediction, "
                "not a confirmed diagnosis. "
                "If symptoms are spreading or severe, "
                "consult a local agricultural expert."
            )


        # --------------------------------------------------
        # FALLBACK FOR OTHER CONDITIONS
        # --------------------------------------------------

        else:

            st.info(

                "Detailed plant-care guidance "
                "for this condition is not "
                "available yet."
            )

            st.warning(

                "This is an AI-assisted prediction, "
                "not a confirmed diagnosis. "
                "Consult a local agricultural "
                "expert if you are concerned "
                "about your plant."
            )


else:

    # Clear stored result if image is removed

    st.session_state.current_image_id = None

    st.session_state.prediction_result = None


# ==========================================================
# 20. FOOTER
# ==========================================================

st.divider()

st.caption(

    "🌿 PlantCare AI | "
    "Powered by EfficientNet-B0 and Grad-CAM"
)

st.caption(

    "AI-assisted plant care guidance. "
    "Predictions are not a definitive diagnosis."
)