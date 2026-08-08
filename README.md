<div align="center">

# 🐱 Cat vs Dog Classifier 🐶

### AI-powered image classification using Deep Learning

<p>
  <img src="https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/TensorFlow-2.21-orange?style=for-the-badge&logo=tensorflow&logoColor=white" />
  <img src="https://img.shields.io/badge/Keras-Deep%20Learning-red?style=for-the-badge&logo=keras&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Hugging%20Face-Model-yellow?style=for-the-badge&logo=huggingface&logoColor=black" />
</p>

<p>
  <a href="https://cat-vs-dog-classifier-1.streamlit.app/">
    <img src="https://img.shields.io/badge/🚀%20LIVE%20DEMO-Try%20Now-success?style=for-the-badge" />
  </a>
  <a href="https://huggingface.co/yashrajan/cat_vs_dog_classifier">
    <img src="https://img.shields.io/badge/🤗%20MODEL-Hugging%20Face-yellow?style=for-the-badge" />
  </a>
</p>

<p><b>Upload an image → Let AI analyze it → Get your prediction 🧠</b></p>

</div>

---

## 🚀 Live Demo

### Try the application

**[🐱🐶 Open Cat vs Dog Classifier](https://cat-vs-dog-classifier-1.streamlit.app/)**

Upload an image of a cat or dog and the application will display the uploaded image together with the model's prediction and confidence.

---

## 📌 About the Project

**Cat vs Dog Classifier** is a deep learning-based binary image classification application that predicts whether an uploaded image contains a **Cat 🐱** or a **Dog 🐶**.

The project uses a TensorFlow/Keras model for image classification and Streamlit for the interactive web interface. The trained model is hosted separately on Hugging Face, while the application source code is maintained on GitHub.

The project demonstrates the complete machine learning deployment workflow:

```text
Dataset
   ↓
Data Preprocessing
   ↓
Model Training
   ↓
Model Evaluation
   ↓
Model Saving
   ↓
Hugging Face Model Hosting
   ↓
Streamlit Application
   ↓
Cloud Deployment
```

---

## ✨ Features

- 🐱 Cat image classification
- 🐶 Dog image classification
- 📤 Image upload through the browser
- 🖼️ Displays the uploaded image
- 🤖 AI-based prediction
- 📊 Prediction confidence
- ⚡ Fast inference
- 🎨 Interactive Streamlit interface
- 🤗 Model hosted on Hugging Face
- ☁️ Deployed using Streamlit Community Cloud
- 💻 Can also be run locally

---

## 🧠 Machine Learning Model

| Specification | Details |
|---|---|
| Task | Binary Image Classification |
| Framework | TensorFlow / Keras |
| Model Format | `.keras` |
| Input Image Size | `150 × 150` |
| Image Channels | RGB |
| Normalization | `1./255` |
| Batch Size | `20` |
| Validation Split | `20%` |
| Classes | Cat, Dog |

### Classification Labels

```text
0 → Cat 🐱
1 → Dog 🐶
```

---

## 🖼️ Image Preprocessing

Before an image is passed to the model, it is:

1. Uploaded by the user
2. Resized to `150 × 150`
3. Converted into numerical pixel values
4. Normalized using:

```python
pixel_value = pixel_value / 255
```

5. Passed to the trained TensorFlow/Keras model
6. Classified as either Cat or Dog

---

## 📊 Dataset

The dataset contains two classes: **Cat** and **Dog**.

### Dataset Structure

```text
cats_vs_dogs/
│
├── train/
│   ├── cat/
│   └── dog/
│
└── test/
    ├── cat/
    └── dog/
```

### Dataset Distribution

| Dataset | 🐱 Cat | 🐶 Dog |
|---|---:|---:|
| Training | 9,992 | 9,975 |
| Testing | 2,498 | 2,494 |

### Total Images

```text
24,959 images
```

During model training, 20% of the training data was used for validation.

---

## 🔄 How the Application Works

```text
                 📷 Uploaded Image
                         │
                         ▼
                ┌─────────────────┐
                │ Image Processing│
                └────────┬────────┘
                         │
                         ▼
                  Resize 150 × 150
                         │
                         ▼
                    Normalize
                      / 255
                         │
                         ▼
                ┌─────────────────┐
                │ TensorFlow/Keras│
                │      Model      │
                └────────┬────────┘
                         │
                         ▼
                   🧠 Prediction
                         │
                   ┌─────┴─────┐
                   ▼           ▼
                🐱 CAT       🐶 DOG
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| 🐍 Python | Programming language |
| 🧠 TensorFlow | Deep learning framework |
| 🔥 Keras | Model development |
| 🔢 NumPy | Numerical operations |
| 🖼️ Pillow | Image processing |
| 🎨 Streamlit | Web application |
| 🤗 Hugging Face | Model hosting |
| ☁️ Streamlit Community Cloud | Deployment |
| 🐙 GitHub | Source code and version control |

---

## 📁 Project Structure

```text
cat-vs-dog-classifier/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
    └── app.png
```

The trained model is hosted on Hugging Face rather than being stored directly in the GitHub repository.

This keeps the GitHub repository lightweight.

---

## 🤗 Model Hosting

The trained model is hosted on Hugging Face:

### `cat_dog_model.keras`

**Hugging Face Repository:**

[🤗 View Model on Hugging Face](https://huggingface.co/yashrajan/cat_vs_dog_classifier)

The Streamlit application loads the trained model from the Hugging Face repository for inference.

---

## 🌐 Deployment

The application is deployed using **Streamlit Community Cloud**.

### Deployment Architecture

```text
                    GitHub
                      │
                      ▼
              ┌───────────────┐
              │    app.py     │
              └───────┬───────┘
                      │
                      ▼
             Streamlit Cloud
                      │
                      ▼
              Hugging Face
                      │
                      ▼
             cat_dog_model.keras
                      │
                      ▼
                  Prediction
```

### 🚀 Live Application

**[Open the deployed application](https://cat-vs-dog-classifier-1.streamlit.app/)**

---

## 📸 Application Preview

Add a screenshot of the deployed Streamlit application to:

```text
screenshots/app.png
```

Then display it here:

![Cat vs Dog Classifier](screenshots/app.png)

---

## 📈 Training and Evaluation

The training process monitors both training and validation performance.

### Metrics

- Training Accuracy
- Validation Accuracy
- Training Loss
- Validation Loss

The validation split helps monitor the model's performance on unseen images during training and helps identify potential overfitting.

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yashrajan-ai/cat-vs-dog-classifier.git
```

### 2. Enter the project directory

```bash
cd cat-vs-dog-classifier
```

### 3. Create a virtual environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Linux / macOS

```bash
python -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Locally

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 📦 Requirements

The project uses Python 3.12 for compatibility with the TensorFlow version used by the application.

Example `requirements.txt`:

```text
streamlit
tensorflow==2.21.0
numpy
pillow
```

---

## 🎯 Future Improvements

Possible improvements for future versions:

- [ ] Transfer learning with a pretrained CNN
- [ ] Data augmentation
- [ ] Improve classification accuracy
- [ ] Better confidence calibration
- [ ] Support more animal classes
- [ ] Batch image prediction
- [ ] Prediction history
- [ ] Drag-and-drop image upload
- [ ] Improved UI/UX
- [ ] Model performance dashboard
- [ ] Mobile-friendly interface

---

## 💡 What I Learned

This project provided practical experience with the complete machine learning lifecycle:

```text
🐾 Dataset Preparation
        ↓
🧹 Data Preprocessing
        ↓
🧠 Deep Learning Model
        ↓
📊 Model Evaluation
        ↓
💾 Model Saving
        ↓
🤗 Hugging Face
        ↓
🎨 Streamlit
        ↓
☁️ Cloud Deployment
```

The main goal was not only to train an image classifier, but also to convert the trained model into a usable real-world AI application.

---

## ⭐ Support

If you found this project useful or interesting:

⭐ Star the repository  
🍴 Fork the repository  
📢 Share the project

---

## 👨‍💻 Author

<div align="center">

### Yash Rajan

**Computer Science Engineering | Artificial Intelligence & Machine Learning**

<a href="https://github.com/yashrajan-ai">
  <img src="https://img.shields.io/badge/GitHub-Yash%20Rajan-black?style=for-the-badge&logo=github" />
</a>

</div>

---

<div align="center">

## 🐱 + 🧠 + 🐶 = ❤️

### Built with Python, TensorFlow, Keras & Streamlit

**Thanks for visiting! ⭐**

</div>
