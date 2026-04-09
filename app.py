import streamlit as st

st.title("BMI Calculator")

st.write("Enter your weight in kilograms and height in meters")

# User inputs
weight = st.number_input("Weight (kg)", min_value=1.0, format="%.2f")
height = st.number_input("Height (m)", min_value=0.1, format="%.2f")

# Calculate BMI
if st.button("Calculate BMI"):
    if height > 0:
        bmi = weight / (height ** 2)
        st.success(f"Your BMI is: {bmi:.2f}")

        # BMI categories
        if bmi < 18.5:
            st.info("Category: Underweight")
        elif 18.5 <= bmi < 24.9:
            st.info("Category: Normal weight")
        elif 25 <= bmi < 29.9:
            st.warning("Category: Overweight")
        else:
            st.error("Category: Obese")
    else:
        st.error("Height must be greater than zero")
      
