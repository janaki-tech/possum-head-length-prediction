
import streamlit as st
import joblib
import pandas as pd

st.set_page_config(page_title="Possum Age Predictor", page_icon="🐾")

st.title("🐾 Possum Age Predictor")
st.write("Enter the possum details to predict its age.")

@st.cache_resource
def load_model():
    return joblib.load("Possum_Age_Predictor_Pipeline.pkl")

try:
    model = load_model()

    st.subheader("Enter Possum Details")

    # Replace these fields with the exact features
    # used when training your model.
    st.info("The input fields must match your model's training columns.")

    st.write("Upload your input data as a CSV file.")
    file = st.file_uploader("Upload CSV", type=["csv"])

    if file is not None:
        data = pd.read_csv(file)
        st.write("Input Data:", data)

        if st.button("Predict Age"):
            predictions = model.predict(data)
            st.success("Prediction completed!")
            st.write("Predicted Age:", predictions)

except Exception as e:
    st.error(f"Error loading model: {e}")
