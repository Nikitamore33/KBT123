import streamlit as st
st.title("Basic Calculator")
num1 = st.number_input("Enter your first number")
num2 = st.number_input("Enter your second number")
operation = st.selectbox("Choose an operation", ["Add", "Sub", "Mult", "Div"])
if st.button("calculate"):
    if operation == "Add":
        st.write("Addition:", num1 + num2)
    elif operation == "Sub":
        st.write("Subtraction:", num1 - num2)
    elif operation == "Mult":
        st.write("Multiplicaation:", num1 * num2)
    elif operation == "Div":
        if num2!=0:
            st.write("Division:", num1 / num2)
        else:
            st.write("Can not divide by zero")