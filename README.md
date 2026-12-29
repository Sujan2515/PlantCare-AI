# PlantCare AI — Automated Plant Disease Detection

PlantCare AI is a deep-learning application that classifies plant leaf images into 15 supported health and disease categories. It uses a fine-tuned EfficientNet-B0 model and Grad-CAM visualizations to help users understand which image regions influenced a prediction.

> **Important:** This application is an educational decision-support prototype. Predictions and confidence scores are not a substitute for diagnosis by an agricultural expert. Grad-CAM highlights influential image regions; it does not perform lesion segmentation or prove that a highlighted region is the cause of a disease.

## Features

- Upload a plant leaf image through a Streamlit interface.
- Classify the image into one of 15 supported classes.
- Display the predicted class and model confidence.
- Generate a Grad-CAM heatmap and overlay for visual explanation.
- Show disease descriptions, symptoms, recommended actions, and prevention information.
- Select CUDA when available and otherwise run inference on CPU.

## Model and evaluation

- **Architecture:** EfficientNet-B0, initialized with ImageNet weights and fine-tuned for the project classes.
- **Input size:** 224 × 224 RGB images.
- **Classes:** 15.
- **Dataset:** PlantVillage subset used in this project.
- **Dataset preparation:** 20,638 images initially; 14 duplicate entries excluded, leaving 20,624 unique images.
- **Split:** 70% training (14,436), 15% validation (3,094), and 15% testing (3,094).
- **Held-out test accuracy:** **97.38%** (3,013 correct predictions out of 3,094 test images).
- **Weighted precision / recall / F1:** 97.41% / 97.38% / 97.38%.

These are results from the project's held-out test split; they do not guarantee the same performance on images from other sources or real field conditions.

## Dataset preprocessing

The training workflow is documented in [Automated_Plant_Disease_Detection.ipynb](notebooks/Automated_Plant_Disease_Detection.ipynb).

1. **Dataset inspection:** The selected PlantVillage subset was organized by class folders. The dataset contained 20,638 images across 15 classes.
2. **Duplicate handling:** Duplicate entries were identified and excluded. The final dataset contained 20,624 unique images (14 duplicate entries removed).
3. **Train/validation/test split:** The unique images were divided into 70% training (14,436 images), 15% validation (3,094 images), and 15% testing (3,094 images).
4. **Image preparation:** Images were resized to 224 × 224 pixels and converted to tensors.
5. **Training augmentation:** The training transform used random horizontal flipping (probability 0.5) and random rotation within ±10 degrees.
6. **Normalization:** ImageNet channel statistics were used: mean `[0.485, 0.456, 0.406]` and standard deviation `[0.229, 0.224, 0.225]`.
7. **Validation and testing transforms:** Validation and test images were resized, converted to tensors, and normalized; random augmentation was not applied to those splits.

The notebook contains the dataset exploration, preprocessing checks, training workflow, evaluation outputs, and Grad-CAM experiments. The PlantVillage dataset itself is not included in this repository; obtain the dataset separately and arrange it in the folder structure expected by the notebook before rerunning the training workflow.

## Model training

The project uses transfer learning with an ImageNet-pretrained EfficientNet-B0.

1. **Classifier adaptation:** The original classifier was replaced with a final fully connected layer producing 15 class scores.
2. **Initial training stage:** The feature extractor was frozen and the classifier was trained using cross-entropy loss and the Adam optimizer (learning rate 0.001) for 10 epochs.
3. **Fine-tuning stage:** The final feature blocks and classifier were unfrozen for fine-tuning. Adam was used with a learning rate of 0.0001 for 5 additional epochs.
4. **Model selection:** The best-performing validation checkpoint was retained and evaluated on the held-out test split.
5. **Evaluation:** The test evaluation produced 97.38% accuracy, with weighted precision of 97.41%, recall of 97.38%, and F1-score of 97.38%.
6. **Checkpoint:** The trained model and class metadata were saved to `saved_models/efficientnet_b0_plant_disease.pth`. The Streamlit application loads this checkpoint for inference; model training is not performed when the app starts.

The results above describe this dataset split and experiment. They should not be interpreted as a guarantee of field performance or as evidence that the model has been validated on every plant variety or image condition.

## Supported classes

1. Pepper__bell___Bacterial_spot
2. Pepper__bell___healthy
3. Potato___Early_blight
4. Potato___Late_blight
5. Potato___healthy
6. Tomato_Bacterial_spot
7. Tomato_Early_blight
8. Tomato_Late_blight
9. Tomato_Leaf_Mold
10. Tomato_Septoria_leaf_spot
11. Tomato_Spider_mites_Two_spotted_spider_mite
12. Tomato__Target_Spot
13. Tomato__Tomato_YellowLeaf__Curl_Virus
14. Tomato__Tomato_mosaic_virus
15. Tomato_healthy

## Repository structure

```text
PlantCare-AI/
├── .streamlit/
│   └── config.toml
├── notebooks/
│   └── Automated_Plant_Disease_Detection.ipynb
├── saved_models/
│   └── efficientnet_b0_plant_disease.pth
├── app.py
├── disease_info.py
├── requirements.txt
└── README.md
```

The trained checkpoint must be present at `saved_models/efficientnet_b0_plant_disease.pth`. The app loads it relative to the location of `app.py`. The disease descriptions and guidance displayed by the application are maintained in `disease_info.py`.

## Using the web application

Open the deployed [PlantCare AI application](https://plantcare-ai-bu7x9f5pr2yxp9aaw5bujf.streamlit.app/).

1. Prepare a clear image of a single plant leaf. Prefer a well-lit image where the leaf and any visible symptoms are in focus.
2. Open the application and use its image uploader to select a supported image file.
3. Review the uploaded image preview.
4. Select the application's **Analyze** action to run the prediction.
5. Read the predicted class and confidence score. The label is the model's most likely class among the 15 supported categories.
6. Review the Grad-CAM heatmap and overlay. These visualize image regions that contributed to the selected model output; they are explanatory aids, not disease masks.
7. Read the displayed disease description, symptoms, recommended actions, and prevention information when available.
8. For another image, upload a new leaf image and run the analysis again.

Use clear leaf photographs where possible. A low-quality image, multiple leaves, unusual lighting, cluttered backgrounds, or a plant/disease outside the supported classes can result in an unreliable prediction. Confirm important plant-health decisions with an agricultural expert.

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/Sujan2515/PlantCare-AI.git
cd PlantCare-AI
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The repository requirements are configured for CPU PyTorch packages. For a local CUDA-enabled setup, install the PyTorch and TorchVision builds matching your CUDA environment instead of using the CPU-only pins.

### 4. Start the application

```bash
python -m streamlit run app.py
```

Streamlit will print a local URL (normally `http://localhost:8501`).

## Deployment

The application is deployed on Streamlit Community Cloud:

**Live app:** https://plantcare-ai-bu7x9f5pr2yxp9aaw5bujf.streamlit.app/

The app uses the repository's `requirements.txt`, loads the committed checkpoint, and performs inference on the available runtime device (CPU when CUDA is unavailable). To deploy a fork, connect the repository to Streamlit Community Cloud, choose branch `main`, and set the main file path to `app.py`. Confirm that the Python version selected for the cloud environment is compatible with the pinned PyTorch and TorchVision versions in `requirements.txt`.

## Explainability note

Grad-CAM uses gradients and intermediate feature maps from the trained network to produce a class-activation heatmap. Treat it as a qualitative explanation of model behavior, not as a medically or agronomically validated localization map.

## Limitations

- The model recognizes only the 15 classes listed above.
- Images outside the training distribution may produce unreliable predictions.
- A high confidence score does not necessarily mean a prediction is correct.
- Real-world performance may differ due to lighting, camera quality, background clutter, plant variety, and field conditions.
- Disease guidance is informational and should be confirmed with a qualified agricultural professional.

## License

No license has been added yet. Unless a license is added, the repository's contents are not automatically granted an open-source reuse license.
