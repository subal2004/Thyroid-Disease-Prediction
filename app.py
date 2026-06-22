import streamlit as st
import pandas as pd
import joblib

# Load model and scaler
model = joblib.load("thyroid_model.pkl")
scaler = joblib.load("scaler.pkl")

st.title("🩺 Thyroid Disease Prediction System")

# Inputs
age = st.number_input("Age", min_value=1, max_value=100, value=30)

gender = st.selectbox("Gender", ["F", "M"])
smoking = st.selectbox("Smoking", ["No", "Yes"])
hx_smoking = st.selectbox("Hx Smoking", ["No", "Yes"])
hx_radio = st.selectbox("Hx Radiothreapy", ["No", "Yes"])

thyroid_function = st.selectbox(
    "Thyroid Function",
    [
        "Euthyroid",
        "Clinical Hyperthyroidism",
        "Clinical Hypothyroidism",
        "Subclinical Hyperthyroidism",
        "Subclinical Hypothyroidism"
    ]
)

physical_exam = st.selectbox(
    "Physical Examination",
    [
        "Single nodular goiter-left",
        "Multinodular goiter",
        "Single nodular goiter-right",
        "Normal",
        "Diffuse goiter"
    ]
)

adenopathy = st.selectbox(
    "Adenopathy",
    ["No", "Right", "Extensive", "Left", "Bilateral", "Posterior"]
)

pathology = st.selectbox(
    "Pathology",
    ["Micropapillary", "Papillary", "Follicular", "Hurthel cell"]
)

focality = st.selectbox(
    "Focality",
    ["Uni-Focal", "Multi-Focal"]
)

risk = st.selectbox(
    "Risk",
    ["Low", "Intermediate", "High"]
)

t_stage = st.selectbox(
    "T",
    ["T1a", "T1b", "T2", "T3a", "T3b", "T4a", "T4b"]
)

n_stage = st.selectbox(
    "N",
    ["N0", "N1b", "N1a"]
)

m_stage = st.selectbox(
    "M",
    ["M0", "M1"]
)

stage = st.selectbox(
    "Stage",
    ["I", "II", "III", "IVA", "IVB"]
)

response = st.selectbox(
    "Response",
    [
        "Indeterminate",
        "Excellent",
        "Structural Incomplete",
        "Biochemical Incomplete"
    ]
)

# Temporary mappings
gender_map = {"F": 0, "M": 1}
yes_no = {"No": 0, "Yes": 1}

if st.button("Predict"):

    data = pd.DataFrame([[
        age,
        gender_map[gender],
        yes_no[smoking],
        yes_no[hx_smoking],
        yes_no[hx_radio],
        0,  # placeholder
        0,  # placeholder
        0,  # placeholder
        0,  # placeholder
        0,  # placeholder
        0,  # placeholder
        0,  # placeholder
        0,  # placeholder
        0,  # placeholder
        0,  # placeholder
        0   # placeholder
    ]], columns=[
        'Age','Gender','Smoking','Hx Smoking',
        'Hx Radiothreapy','Thyroid Function',
        'Physical Examination','Adenopathy',
        'Pathology','Focality','Risk',
        'T','N','M','Stage','Response'
    ])

    data = scaler.transform(data)

    prediction = model.predict(data)[0]

    st.success(f"Prediction: {prediction}")
    