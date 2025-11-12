# import streamlit as st
# import pandas as pd
# import joblib

# model = joblib.load('diabetes_model.pkl')

# st.title("🩺 Diabetes Prediction System")

# Pregnancies = st.number_input("Pregnancies")
# Glucose = st.number_input("Glucose")
# BloodPressure = st.number_input("Blood Pressure")
# SkinThickness = st.number_input("Skin Thickness")
# Insulin = st.number_input("Insulin")
# BMI = st.number_input("BMI")
# DiabetesPedigreeFunction = st.number_input("Diabetes Pedigree Function")
# Age = st.number_input("Age")

# if st.button("Predict"):
#     data = [[Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]]
#     prediction = model.predict(data)
#     if prediction[0] == 1:
#         st.error("The person is likely to have diabetes 😷")
#     else:
#         st.success("The person is likely NOT to have diabetes 💪")

import streamlit as st
import pandas as pd
import joblib
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset and model
df = pd.read_csv("diabetes.csv")
model = joblib.load("diabetes_model.pkl")

# Streamlit Page Setup
st.set_page_config(page_title="Diabetes Risk Prediction", page_icon="🩺", layout="wide")

# Sidebar Navigation
page = st.sidebar.selectbox(" Select Page", ["Prediction", "Data Insights"])

# ==============================
# PAGE 1: PREDICTION
# ==============================
if page == "Prediction":
    st.title(" Diabetes Prediction System")

    st.write("Enter the patient details below to predict the likelihood of diabetes.")

    # Input Fields
    col1, col2 = st.columns(2)
    with col1:
        Pregnancies = st.number_input("Pregnancies", min_value=0, max_value=20, value=1)
        Glucose = st.number_input("Glucose", min_value=0, max_value=300, value=120)
        BloodPressure = st.number_input("Blood Pressure", min_value=0, max_value=200, value=80)
        SkinThickness = st.number_input("Skin Thickness", min_value=0, max_value=100, value=20)
    with col2:
        Insulin = st.number_input("Insulin", min_value=0, max_value=900, value=85)
        BMI = st.number_input("BMI", min_value=0.0, max_value=70.0, value=28.0)
        DiabetesPedigreeFunction = st.number_input("Diabetes Pedigree Function", min_value=0.0, max_value=3.0, value=0.5)
        Age = st.number_input("Age", min_value=1, max_value=120, value=30)

    if st.button(" Predict"):
        data = [[Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]]
        prediction = model.predict(data)
        if prediction[0] == 1:
            st.error(" The person is likely to have diabetes.")
        else:
            st.success(" The person is likely NOT to have diabetes.")

# ==============================
# PAGE 2: DATA INSIGHTS
# ==============================
elif page == "Data Insights":
    st.title(" Diabetes Dataset Insights")

    st.subheader("1️ Basic Overview")
    st.write(df.describe())

    st.subheader("2️ Outcome Distribution")
    fig1, ax1 = plt.subplots()
    sns.countplot(data=df, x="Outcome", palette="coolwarm", ax=ax1)
    st.pyplot(fig1)

    st.subheader("3️ Correlation Heatmap")
    fig2, ax2 = plt.subplots(figsize=(8, 6))
    sns.heatmap(df.corr(), annot=True, cmap="coolwarm", ax=ax2)
    st.pyplot(fig2)

    st.subheader("4️ Glucose vs. BMI by Outcome")
    fig3, ax3 = plt.subplots()
    sns.scatterplot(data=df, x="Glucose", y="BMI", hue="Outcome", palette="viridis", ax=ax3)
    st.pyplot(fig3)

    st.subheader("5️ Age Distribution")
    fig4, ax4 = plt.subplots()
    sns.histplot(df["Age"], bins=20, kde=True, color="skyblue", ax=ax4)
    st.pyplot(fig4)

    st.markdown("---")
    st.info(" Insights: High glucose and BMI levels are major indicators of diabetes risk.")
