from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
import uvicorn
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(
    title="chatbot for learning",
    version="1.0.0",
    description="simple chatbot for learning"
)

# Initialize model
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

# Prompt
prompt = ChatPromptTemplate.from_template(
    """
    You are a programming tutor.
    The user will ask about a {topic} or code.
    You should answer questions related to coding or programming only.
    If the question is not related to programming, politely refuse.
    """
)

# Chain
chain = prompt | model


# ✅ Chat endpoint
@app.post("/chatbot")
async def chatbot(topic: str):
    response = chain.invoke({"topic": topic})
    return {
        "question": topic,
        "answer": response.content
    }


if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)
