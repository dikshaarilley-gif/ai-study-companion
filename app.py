import streamlit as st

st.set_page_config(page_title="AI Study Companion")

st.title("AI Study Companion")
st.write("This app helps students get instant guidance.")

question = st.text_input("Enter your question:")

if question:
    st.write("You asked:", question)
    st.write("This is a demo response from the AI assistant.")
