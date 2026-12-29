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
├── app.py
├── disease_info.py
├── requirements.txt
├── saved_models/
│   └── efficientnet_b0_plant_disease.pth
└── .streamlit/
    └── config.toml
```

The trained checkpoint must be present at `saved_models/efficientnet_b0_plant_disease.pth`. The app loads it relative to the location of `app.py`.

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

The application is intended for deployment on Streamlit Community Cloud. Select this repository, set the application entry point to `app.py`, and deploy. The current requirements target CPU inference; cloud installation, resource usage, and live performance should be validated after deployment.

### Deployed App link - https://plantcare-ai-bu7x9f5pr2yxp9aaw5bujf.streamlit.app/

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
