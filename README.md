
# 🛡️ AI/ML Threat Prediction System

An AI-powered cybersecurity project that analyzes network activity and predicts potential security threats using Machine Learning.

## 🚀 Project Overview

The Threat Prediction System uses Machine Learning to identify suspicious network activities and classify them as normal or potentially threatening.

It includes a Streamlit dashboard for monitoring and visualizing threat predictions.

## ✨ Key Features

- AI/ML-based threat prediction
- Network activity monitoring
- Login activity tracking
- Threat probability analysis
- Risk classification: Low, Medium and High
- Interactive Streamlit dashboard
- Threat history tracking
- Random Forest machine learning model

## 🛠️ Technologies Used

- Python
- Machine Learning
- Scikit-learn
- Pandas
- NumPy
- Streamlit
- Plotly
- Joblib
- PSUtil

## 📂 Project Structure

```text
ThreatPrediction/
│
├── model/
│   ├── threat_model.pkl
│   └── live_threat_model.pkl
│
├── data/
├── logs/
├── .streamlit/
├── app.py
├── collect_data.py
├── network_monitor.py
├── predict_threat.py
├── prepare_dataset.py
├── prepare_live_dataset.py
├── threat_detection.py
├── threat_history.py
├── train_live_model.py
├── train_model.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation

1. Clone this repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd ThreatPrediction
```

3. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

4. Configure your Streamlit secrets in:

`.streamlit/secrets.toml`

Example:

```toml
APP_USERNAME = "your_username"
APP_PASSWORD = "your_private_password"
```

5. Run the application:

```bash
python -m streamlit run app.py
```

## 🤖 Machine Learning Model

The project uses a Random Forest Classifier to analyze activity-related features and predict potential threats.

## 🎯 Project Objective

To demonstrate how Artificial Intelligence and Machine Learning can support cybersecurity by identifying suspicious network behavior.

## 👩‍💻 Developer

**NeuralNidhi**

AI & Machine Learning Enthusiast

---

⭐ If you find this project interesting, feel free to explore the repository!
