import streamlit as st
import google.generativeai as genai

st.title("Hello, Streamlit!")

user_input = st.text_area("Enter your text for summarization:")
genai.configure(api_key="AIzaSyBXGyLJHHxfrYUaYLvwlCFHpqrX9scwhrA")