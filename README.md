# 🩺 Diabetes Prediction System

An **AI-powered healthcare application** that predicts the likelihood of diabetes based on patient medical attributes using a trained **Artificial Neural Network (ANN)** model.

Built with **TensorFlow/Keras**, **Flask**, and a modern **glassmorphism-inspired UI**, this project helps users quickly assess diabetes risk based on health measurements such as glucose level, BMI, blood pressure, insulin, and age.

---

## 📖 Table of Contents

- Overview
- Features
- Tech Stack
- Dataset
- Project Structure
- Installation
- Usage
- Model Architecture
- Input Parameters
- Deployment
- Future Enhancements
- Author

---

# 🧬 Overview

Diabetes is one of the most common chronic diseases worldwide. Early identification of diabetes risk can help individuals seek medical attention and make lifestyle changes before severe complications occur.

This application uses a trained **Artificial Neural Network (ANN)** to analyze health metrics and predict whether a patient has a high or low likelihood of diabetes.

The model is trained using the **Pima Indians Diabetes Dataset** and predicts outcomes based on:

- Pregnancies
- Glucose
- Blood Pressure
- Skin Thickness
- Insulin
- BMI
- Diabetes Pedigree Function
- Age

---

# ✨ Features

### 🤖 AI-Based Prediction

Uses a trained Artificial Neural Network built with TensorFlow/Keras.

### 📊 Real-Time Risk Assessment

Instantly predicts:

- High Diabetes Risk
- Low Diabetes Risk

### 📈 Confidence Score

Displays prediction confidence percentage.

### 🎨 Modern Glassmorphism UI

Includes:

- Animated gradients
- Glass cards
- Smooth transitions
- Responsive layout

### 📱 Mobile Friendly

Works seamlessly on:

- Desktop
- Tablet
- Mobile

### ⚡ Fast Predictions

Model is loaded once and predictions take only milliseconds.

### 🛡 Input Validation

Handles:

- Empty fields
- Invalid values
- Missing model files
- Missing scaler files

---

# 🛠 Tech Stack

| Category | Technology |
|----------|------------|
| Backend | Flask |
| Machine Learning | TensorFlow / Keras |
| Data Processing | NumPy, Pandas |
| Data Scaling | Scikit-Learn |
| Frontend | HTML5, CSS3 |
| UI Design | Glassmorphism |
| Deployment | Render |
| Production Server | Gunicorn |

---

# 📊 Dataset

The model is trained using the Pima Indians Diabetes Dataset.

### Sample Data

```csv
Pregnancies,Glucose,BloodPressure,SkinThickness,Insulin,BMI,DiabetesPedigreeFunction,Age,Outcome
6,148,72,35,0,33.6,0.627,50,1
1,85,66,29,0,26.6,0.351,31,0
8,183,64,0,0,23.3,0.672,32,1
1,89,66,23,94,28.1,0.167,21,0
```

### Target Column

```text
Outcome

0 = Non-Diabetic
1 = Diabetic
```

---

# 📂 Project Structure

```text
Diabetes-Prediction-System/
│
├── app.py
├── scaler.pkl
├── diabetes_model.keras
├── requirements.txt
├── render.yaml
│
├── templates/
│   └── index.html
│
└── README.md
```

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone https://github.com/your-username/Diabetes-Prediction-System.git

cd Diabetes-Prediction-System
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Run Application

```bash
python app.py
```

---

## 5. Open Browser

```text
http://127.0.0.1:5000
```

---

# 🚀 Usage

### Step 1

Enter:

```text
Pregnancies
Glucose
Blood Pressure
Skin Thickness
Insulin
BMI
Diabetes Pedigree Function
Age
```

### Step 2

Click:

```text
Predict Diabetes Risk
```

### Step 3

View:

- Prediction Result
- Confidence Percentage
- Risk Classification

---

# 🧠 Model Architecture

The prediction model uses a fully connected Artificial Neural Network.

### Network Structure

```text
Input Layer (8 Features)

        ↓

Dense Layer (128 Neurons)

        ↓

Dense Layer (64 Neurons)

        ↓

Dense Layer (32 Neurons)

        ↓

Output Layer (1 Neuron)
```

### Activation Functions

```text
ReLU
Sigmoid
```

### Loss Function

```text
Binary Cross Entropy
```

### Optimizer

```text
Adam / RMSProp
```

---

# 📋 Input Parameters

| Feature | Description |
|----------|------------|
| Pregnancies | Number of pregnancies |
| Glucose | Plasma glucose concentration |
| BloodPressure | Diastolic blood pressure |
| SkinThickness | Triceps skin fold thickness |
| Insulin | Serum insulin level |
| BMI | Body Mass Index |
| DiabetesPedigreeFunction | Genetic diabetes likelihood |
| Age | Patient age |

---

# 🎯 Prediction Output

### Low Risk

```text
✅ Low Diabetes Risk
```

### High Risk

```text
⚠️ High Diabetes Risk
```

### Example Output

```text
Prediction:
High Diabetes Risk

Confidence:
86.42%
```

---

# ☁️ Deployment

## Deploy on Render

### Build Command

```bash
pip install -r requirements.txt
```

### Start Command

```bash
gunicorn app:app
```

---

## render.yaml

```yaml
services:
  - type: web
    name: diabetes-prediction-system
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: gunicorn app:app
```

---

# 📦 requirements.txt

```txt
Flask==3.1.2
gunicorn==23.0.0
numpy
pandas
scikit-learn
tensorflow
```

---

# 🔮 Future Enhancements

### 📈 Health Dashboard

Visualize:

- Glucose trends
- BMI statistics
- Risk factors

### 🧾 PDF Report

Generate downloadable medical reports.

### 🌍 Multi-Language Support

Support:

- English
- Hindi
- Malayalam
- Tamil

### 🤖 Explainable AI

Display:

- Feature importance
- Model reasoning
- Prediction insights

### 🌦 Lifestyle Recommendations

Suggest:

- Diet plans
- Exercise routines
- Health improvements

---

# 👨‍💻 Author

## Suraj Prakash Verma

**Software Engineer | AI/ML Enthusiast | Integration Developer**

### GitHub

```text
https://github.com/surajprakashverma
```

### LinkedIn

```text
https://linkedin.com/in/surajprakashverma
```

---

# 📝 License

This project is licensed under the **MIT License**.

You are free to use, modify, and distribute this project for learning and research purposes.

---

# 🙏 Acknowledgements

- TensorFlow Team
- Scikit-Learn Community
- Flask Community
- Kaggle Dataset Contributors
- Open Source Machine Learning Ecosystem

---

⭐ **If you found this project useful, please give it a Star on GitHub!** ⭐