# Diabetes-Risk-Prediction

## Overview

Diabetes-Risk-Prediction is a machine learning-based web application that predicts the likelihood of diabetes in a patient based on key medical parameters. The project uses a trained classification model and provides an interactive dashboard built with Streamlit for real-time predictions and data insights.

This project was developed to gain hands-on experience in machine learning model building, data analysis, and web application deployment.

---

## Features

* Predicts diabetes risk based on patient health inputs
* Interactive Streamlit web interface
* Real-time prediction results
* Data insights and visual analytics dashboard
* Correlation heatmaps and statistical summaries
* Visual understanding of dataset patterns

---

## Dataset

The model is trained on a diabetes dataset containing medical diagnostic data.

### Input Features:

* Pregnancies
* Glucose level
* Blood Pressure
* Skin Thickness
* Insulin level
* BMI (Body Mass Index)
* Diabetes Pedigree Function
* Age

### Output:

* **0 → No Diabetes**
* **1 → Diabetes**

---

## Technologies Used

* Python
* Streamlit
* Pandas
* Scikit-learn
* Matplotlib

---

## Project Workflow

1. Load and explore the dataset using Pandas
2. Perform data preprocessing and analysis
3. Train a machine learning classification model
4. Save the trained model using Joblib
5. Build an interactive Streamlit application
6. Take patient input through UI
7. Predict diabetes risk using the trained model
8. Display prediction results and data visualizations

---

## How to Run the Project

### Clone the Repository

```bash
git clone https://github.com/your-username/Diabetes-Risk-Prediction.git
cd Diabetes-Risk-Prediction
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

---

## Project Structure

```
Diabetes-Risk-Prediction/
│
├── app.py
├── diabetes_model.pkl
├── diabetes.csv
├── requirements.txt
└── README.md
```

---

## Key Insights

* High glucose levels strongly correlate with diabetes risk
* BMI and age are important contributing factors
* Patients with higher glucose and BMI values are more likely to be classified as diabetic

---

## Learning Outcomes

* Machine learning model development
* Data preprocessing and analysis
* Model serialization and deployment
* Building interactive dashboards using Streamlit
* Data visualization using Matplotlib

---

## Disclaimer

This project is for educational purposes only and should not be used as a medical diagnostic tool in real-world scenarios.
