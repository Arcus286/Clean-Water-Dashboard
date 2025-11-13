# 💧 Clean Water Dashboard – AI-Powered Water Potability Predictor

An interactive web application that predicts whether water is safe to drink based on chemical and physical parameters.  
Built with **React (frontend)** and **Flask (backend)**, the dashboard combines machine learning, data visualization, and practical water-treatment simulations.

---

## 🚀 Features

| # | Feature | Description |
|---|----------|-------------|
| 1️⃣ | **One-Click Water Source Presets** | Choose a preset (Household, Borewell, River, Tanker) to auto-fill realistic values for all parameters. |
| 2️⃣ | **Smart Sliders & Ranges** | Adjust each parameter with responsive sliders, safe-range hints, and synchronized numeric boxes. |
| 3️⃣ | **AI-Driven Treatment Simulator** | If the water is unsafe, the app detects which parameters caused it and lets you simulate adding chemicals (like lime or carbon) to improve quality. |
| 4️⃣ | **Modular Chemical Fix System** | Treatments are defined in a simple config, so new chemical fixes can be added easily. |
| 5️⃣ | **Auto Re-calculation & Live Feedback** | As you adjust values, the app automatically re-predicts potability using the trained models. |
| 6️⃣ | **Safe Disposal Advisor** | For extremely unsafe water, the system displays clear disposal and safety recommendations. |

---

## 🧠 Machine Learning Models

The backend uses three trained models:
- **Random Forest**
- **XGBoost**
- **Meta Model (ensemble)** combining both for final prediction

Each model is stored as:
random_forest_model.pkl
xgboost_model.pkl
meta_model.pkl

## 🧩 Tech Stack

| Layer | Technology |
|--------|-------------|
| Frontend | React, Recharts, Axios, GaugeChart, CSS |
| Backend | Flask, Flask-CORS, Joblib, NumPy |
| ML | Random Forest, XGBoost, Meta-Learning |
| Visuals | Radar Chart, Gauge Chart |

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

### 2. Backend Setup
cd backend
pip install flask flask-cors joblib numpy
python server.py

The Flask server runs on http://127.0.0.1:5000

### 3. Front End Setup 
cd frontend
npm install axios recharts react-gauge-chart --legacy-peer-deps
npm start

The React app runs on http://localhost:3000

## How it works
1. Input water quality parameters manually or use presets.

2. Click Predict → Flask backend processes data and returns:

    Potability verdict (Safe ✅ / Unsafe ⚠ / Needs Lab Testing 🧪)

    Confidence score

    Unsafe parameters

3. If unsafe, treatment sliders appear — simulate adding chemicals and watch live updates.

4. For severe cases, a disposal guide is shown.