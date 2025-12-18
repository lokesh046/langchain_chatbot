import requests
import streamlit as st

def gemini_response(input_text):
    response = requests.post(
        "http://localhost:8000/chatbot",
        params={"topic": input_text}   # 👈 FastAPI expects query param
    )
    return response.json()

st.title("Simple Chatbot using LangChain + FastAPI")

input_text = st.text_input("Write your topic to explain:")

if input_text:
    result = gemini_response(input_text)
    st.write(result["answer"])
