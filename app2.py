import streamlit as st

st.title("Hello, some basic command like slider !")

age = st.slider("Enter your age:",1,100)
city = st.selectbox("choose your city",["delhi","mumbai","bangalore","chennai","kolkata"])

if st.button("Submit"):
    st.write("Show Details ")
    st.write(f"You are age" , age)
    st.write(f"You live in ",city)    