import google.generativeai as genai
import streamlit as st

genai.configure(api_key="AIzaSyBXGyLJHHxfrYUaYLvwlCFHpqrX9scwhrA")

for m in genai.list_models():
    print(m.name)
