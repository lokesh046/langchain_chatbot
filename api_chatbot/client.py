import requests
import streamlit as st

def genimi_response(input_text):
    response = requests.post("http://localhost:8000/chatbot/invoke",
    json = {"input":{"topic":input_text}})

    return response.json()

st.title("simple chatbot using langchain ")
input_text = st.text_input("write your topic to explain ")

if input_text:
    st.write(genimi_response(input_text))