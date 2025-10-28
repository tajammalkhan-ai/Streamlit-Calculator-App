import streamlit as st

# ---------------------------
# Streamlit Calculator App
# ---------------------------
st.set_page_config(page_title="🧮 Streamlit Calculator", layout="centered")

st.title("🧮 Simple Calculator")
st.markdown("Perform basic arithmetic operations with ease!")

# --- Inputs ---
num1 = st.number_input("Enter first number:", value=0.0, step=0.1)
num2 = st.number_input("Enter second number:", value=0.0, step=0.1)

# --- Operation Selection ---
operation = st.selectbox(
    "Select Operation",
    ("Addition (+)", "Subtraction (-)", "Multiplication (×)", "Division (÷)")
)

# --- Compute ---
result = None
if st.button("Calculate"):
    if operation == "Addition (+)":
        result = num1 + num2
    elif operation == "Subtraction (-)":
        result = num1 - num2
    elif operation == "Multiplication (×)":
        result = num1 * num2
    elif operation == "Division (÷)":
        if num2 != 0:
            result = num1 / num2
        else:
            st.error("❌ Division by zero is not allowed.")
    
    if result is not None:
        st.success(f"✅ Result: {result}")

# --- Footer ---
st.markdown("---")
st.caption("Built with ❤️ using Streamlit")
