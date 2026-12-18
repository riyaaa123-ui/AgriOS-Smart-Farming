# 🌱 AgriOS – AI-Based Smart Farming & Irrigation System

**An intelligent agriculture platform combining machine learning, data analytics, and web technologies to support smarter farming decisions.**

AgriOS is a smart farming solution designed to assist farmers through technology-driven agricultural insights. The platform brings together multiple agricultural modules in one web-based application, helping users explore crop-related information, identify plant diseases, monitor irrigation requirements, and understand agricultural market trends.

The project integrates machine learning models with a Flask-based web application to make agricultural information more accessible and useful.

---

## 📌 Project Overview

Agriculture depends on several interconnected factors, including crop health, water availability, soil conditions, weather, and market prices. Making decisions across these areas can be challenging when information is scattered across different sources.

AgriOS aims to address this challenge by bringing multiple smart agriculture functionalities together in a single platform.

### Key Objectives

- Support data-driven agricultural decision-making.
- Assist in identifying plant diseases using image-based machine learning.
- Provide intelligent irrigation-related predictions.
- Analyse agricultural market price trends.
- Explore crop yield prediction using machine learning.
- Offer an accessible web interface for interacting with these functionalities.

---

## 🚀 Core Modules

### 1. 🌿 Crop Recommendation

Provides crop-related recommendations based on agricultural input data using a machine-learning-based approach.

### 2. 🍃 Plant Disease Detection

Uses a deep-learning image classification model based on EfficientNet to identify plant diseases from leaf images.

**Implementation components:**
- EfficientNet-based image classification.
- Trained model and class-index mapping.
- Image-based prediction workflow.
- Grad-CAM-based visual explanation support.

### 3. 💧 Smart Irrigation System

Uses a trained machine learning model to support irrigation-related predictions and assist with water-management decisions.

### 4. 📈 Agricultural Market Price Forecasting

Uses time-series forecasting techniques to analyse agricultural commodity price trends.

**Implementation components:**
- LSTM-based forecasting.
- Scaler-based data preprocessing.
- Commodity-level historical data.
- ARIMA forecasting results for additional time-series analysis.

### 5. 🌾 Crop Yield Prediction

Includes a machine-learning-based crop yield prediction component with associated preprocessing and encoding files.

The training and prediction workflow depends on the required agricultural dataset and model artifacts.

### 6. 💬 Feedback and User Interaction

The application includes user-facing functionality and database-backed components for storing relevant application information and supporting feedback-related workflows.

---

## 🧠 Machine Learning & AI

AgriOS combines different machine-learning approaches according to the requirements of individual modules.

| Component | Technology / Approach |
|---|---|
| Plant disease detection | EfficientNet |
| Image explainability | Grad-CAM |
| Market forecasting | LSTM |
| Time-series analysis | ARIMA |
| Crop yield prediction | Machine learning |
| Crop recommendation | Machine learning |
| Irrigation prediction | Machine learning |

The project uses trained model artifacts and preprocessing components to connect model predictions with the web application.

---

## 🛠️ Technology Stack

**Backend**
- Python
- Flask
- Flask-SQLAlchemy
- REST-style application workflows

**Frontend**
- HTML5
- CSS3
- JavaScript
- Responsive web interface

**Database**
- SQLite
- Flask-SQLAlchemy

**AI / Machine Learning**
- TensorFlow
- Keras
- Scikit-learn
- NumPy
- Pandas
- Joblib

**Development Tools**
- Git
- GitHub
- Visual Studio Code

---

## 🏗️ Project Architecture

AgriOS follows a modular application structure in which the frontend, backend, database, and machine-learning components work together.

```text
AgriOS/
│
├── app.py
├── create_admin.py
├── requirements.txt
├── .env.example
├── .gitignore
│
├── templates/
│   └── HTML application pages
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── model/
│   └── Trained model artifacts
│
├── utils/
│   └── Supporting application utilities
│
├── lstm_train.py
└── train_yield_model.py
```

*The structure above is a simplified overview. Refer to the repository for the actual uploaded files and directories.*

---

## ⚙️ Installation and Setup

### Prerequisites

- Python installed on your system.
- Git.
- Visual Studio Code or another Python IDE.

### Step 1: Clone the repository

```bash
git clone https://github.com/riyaaa123-ui/AgriOS-Smart-Farming.git
cd AgriOS-Smart-Farming
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```cmd
venv\Scripts\activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

Set your own secure Flask secret key:

```env
FLASK_SECRET_KEY=your_generated_secret_key
```

Do not upload your `.env` file or private credentials to GitHub.

### Step 5: Prepare required data and model files

Some datasets and large model artifacts are intentionally not included in this GitHub upload.

Restore the required files in their expected project locations before running the corresponding modules.

### Step 6: Run the application

```bash
python app.py
```

Open the local application address displayed in your terminal.

---

## 📂 Dataset and Model Availability

The repository contains application source code and selected trained model artifacts.

Some files are excluded because of their size, local-data nature, or the need to verify their original distribution permissions.

In particular:

- `merged.csv` – required by the market-data forecasting workflow.
- `crop_yield.csv` – required by the crop-yield training workflow.
- `yield_model.pkl` – a large trained model file excluded because it exceeds GitHub's standard 100 MB individual file limit.
- Local databases, uploaded files, and environment credentials are not included.

These files must be obtained from their appropriate sources or regenerated before running the dependent workflows.

---

## 🔐 Security and Repository Practices

The project repository excludes:
- Environment files containing secrets.
- Local database files.
- Python virtual environments.
- Uploaded user files.
- Large files that exceed GitHub's individual file-size limit.

An example environment configuration is provided to help developers configure their own local setup.

---

## 🔮 Future Improvements

Potential areas for further development include:

- Integration of reliable real-time weather and agricultural data sources.
- Improved model performance through larger and more diverse datasets.
- More detailed prediction visualizations and analytics.
- Enhanced multilingual accessibility.
- Cloud deployment and scalable model-serving infrastructure.
- Improved explainability and monitoring of machine-learning predictions.
- Better integration between agricultural modules.

---

## 👩‍💻 Project Contribution

This project was developed collaboratively as a smart agriculture solution.

My primary contribution focused on the software development side of the platform, including:

- Frontend development and user-interface implementation.
- Backend development using Python and Flask.
- Integration of application components with the database.
- Connecting machine-learning functionalities with the web application.
- Supporting application workflows and overall system integration.

The project also involved collaborative work on individual machine-learning modules.

---

## 🎯 Project Vision

AgriOS aims to demonstrate how artificial intelligence, machine learning, and web technologies can be combined to create practical solutions for agricultural challenges.

By bringing different agricultural functionalities into one platform, the project explores a more connected and data-driven approach to smart farming.

**AgriOS – Smarter Insights. Better Farming. Sustainable Agriculture.**

---

*Developed as a collaborative academic project at VIT Bhopal University.*
