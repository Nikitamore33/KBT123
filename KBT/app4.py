import streamlit as st
st.title("simple chatbot")
question=st.text_input("Ask me anything")
if st.button("ask"):
   st.write("your question is ", question)
   st.write("chatbot is under the process i will reply soon")