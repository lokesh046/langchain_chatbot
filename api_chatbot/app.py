from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langserve import add_routes
import uvicorn
import os
from dotenv import load_dotenv
load_dotenv()

app = FastAPI(
    title = "chatbot for learning",
    version = '1.0.0',
    description = "simple chatbot for learning"
)

add_routes(
    app,ChatGoogleGenerativeAI(model="gemini-2.5-flash"),
    path="/googleai"
)
model =  ChatGoogleGenerativeAI(model="gemini-2.5-flash")

prompt = ChatPromptTemplate.from_template("you are a programming tutor. the user will ask about a {topic} or code. you should answer questions related to that topic and you should not answer questions not related to coding or programming.")

add_routes(
    app,
    prompt|model,path="/chatbot"
)

if __name__ == "__main__":
    uvicorn.run(app,host="localhost",port=8000)
    