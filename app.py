# import streamlit as st
# import pickle
# import numpy as np

# # Load model
# with open("xgb_model.pkl", "rb") as file:
#     model = pickle.load(file)

# st.set_page_config(page_title="Milk Quality Prediction", layout="centered")
# st.title("🥛 Milk Quality Prediction")

# st.write("Enter milk parameters to predict quality")

# ph = st.number_input("pH", 0.0, 14.0, step=0.1)
# temperature = st.number_input("Temperature", 0, 100)
# taste = st.selectbox("Taste", ["Good", "Bad"])
# odor = st.selectbox("Odor", ["Good", "Bad"])
# fat = st.selectbox("Fat Content", ["Optimal", "Not Optimal"])
# turbidity = st.selectbox("Turbidity", ["High", "Low"])
# colour = st.number_input("Colour", 0 , 255)

# # Encode categorical inputs
# taste = 1 if taste == "Good" else 0
# odor = 1 if odor == "Good" else 0
# fat = 1 if fat == "Optimal" else 0
# turbidity = 1 if turbidity == "High" else 0

# if st.button("Predict"):
#     input_data = np.array([[ph, temperature, taste, odor, fat, turbidity, colour]])
#     prediction = model.predict(input_data)

#     if prediction[0] == 0:
#         st.error("Milk Quality: LOW")
#     elif prediction[0] == 1:
#         st.warning("Milk Quality: MEDIUM")
#     else:
#         st.success("Milk Quality: HIGH")


import streamlit as st
import pickle
import numpy as np

# Load model
with open("xgb_model.pkl", "rb") as file:
    model = pickle.load(file)

st.set_page_config(page_title="Milk Quality Prediction", layout="centered")
st.title("🥛 Milk Quality Prediction")

st.write("Enter milk parameters to predict quality")

ph = st.number_input("pH", 0.0, 14.0, step=0.1)
temperature = st.number_input("Temperature", 0, 100)
taste = st.selectbox("Taste", ["Good", "Bad"])
odor = st.selectbox("Odor", ["Good", "Bad"])
fat = st.selectbox("Fat Content", ["Optimal", "Not Optimal"])
turbidity = st.selectbox("Turbidity", ["High", "Low"])

# 👇 Colour as text instead of number
colour_text = st.selectbox(
    "Milk Colour",
    ["White", "Off-White", "Yellowish", "Other"]
)

# Encode categorical inputs
taste = 1 if taste == "Good" else 0
odor = 1 if odor == "Good" else 0
fat = 1 if fat == "Optimal" else 0
turbidity = 1 if turbidity == "High" else 0

# Map colour text to numeric value (MODEL FRIENDLY)
colour_map = {
    "White": 255,
    "Off-White": 230,
    "Yellowish": 200,
    "Other": 150
}
colour = colour_map[colour_text]

if st.button("Predict"):
    input_data = np.array([[ph, temperature, taste, odor, fat, turbidity, colour]])
    prediction = model.predict(input_data)

    if prediction[0] == 0:
        st.error("🥛 Milk Quality: LOW")
    elif prediction[0] == 1:
        st.warning("🥛 Milk Quality: MEDIUM")
    else:
        st.success("🥛 Milk Quality: HIGH")