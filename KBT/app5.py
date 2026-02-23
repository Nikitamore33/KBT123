import streamlit as st
st.markdown("""
     <style>       
            .stButton>button {
                 background-color: green;
                 color: white;
                 border-radius: 30px;
            }
    </style>


""", unsafe_allow_html=True
    
)









st.title("Welcome to basic streamlit app")

first=st.text_input("enter your first name")
last=st.text_input("enter your last name")
age=st.slider("select your age",1,100)

if st.button("show details"):
    st.write("First Name", first)
    st.write("Last Name", last)
    st.write("Age", age)
    