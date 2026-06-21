
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from dotenv import load_dotenv

import requests
import os

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():

    return {
        "message":
        "RF AI Backend Running"
    }

@app.post("/chat")
async def chat(request: ChatRequest):

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",

        headers={
            "Authorization":
            f"Bearer {GROQ_API_KEY}",

            "Content-Type":
            "application/json"
        },

        json={
            "model":
            "llama-3.1-8b-instant",

            "messages": [
                {
                    "role": "system",
                    "content":
                    "You are RF AI."
                },
                {
                    "role": "user",
                    "content":
                    request.message
                }
            ]
        }
    )

    data = response.json()

    return {
        "response":
        data["choices"][0]
        ["message"]["content"]
    }

