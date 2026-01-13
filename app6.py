import streamlit as st
import google.generativeai as genai

st.title("Hello, Streamlit AI!")
user_input = st.text_area("Enter your text for AI generation:")
genai.configure(api_key="YOUR_API_KEY_HERE")    

model= genai.GenerativeModel("AIzaSyBXGyLJHHxfrYUaYLvwlCFHpqrX9scwhrA")

if user_input:
    response = model.generate_content(user_input)
    st.write("AI Response:",response.text)