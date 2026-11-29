import streamlit as st

from predict import predict


st.title("Iris Species Predictor")
st.write(
    "Enter an iris flower's four measurements in centimeters, then click "
    "Predict to see its predicted species."
)

sepal_length = st.number_input(
    "Sepal length (cm)", min_value=0.0, value=5.1, step=0.1, format="%.1f"
)
sepal_width = st.number_input(
    "Sepal width (cm)", min_value=0.0, value=3.5, step=0.1, format="%.1f"
)
petal_length = st.number_input(
    "Petal length (cm)", min_value=0.0, value=1.4, step=0.1, format="%.1f"
)
petal_width = st.number_input(
    "Petal width (cm)", min_value=0.0, value=0.2, step=0.1, format="%.1f"
)

if st.button("Predict"):
    features = [sepal_length, sepal_width, petal_length, petal_width]
    species = predict(features)
    st.success(f"Predicted species: {species}")
