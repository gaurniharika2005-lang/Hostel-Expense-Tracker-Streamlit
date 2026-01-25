import numpy as np
import streamlit as st
import pickle



# load model
model = pickle.load(open("expense_model.pkl", "rb"))

st.title("Hostel Expense Prediction")

# user inputs
food = st.number_input("Food Expense", min_value=0)
travel = st.number_input("Travel Expense", min_value=0)
misc = st.number_input("Misc Expense", min_value=0)


if st.button("Predict"):
    input_data = np.array([[food, travel, misc]])
    prediction = model.predict(input_data)

    st.success(f"Predicted Expense: ₹{prediction[0]:.2f}")
