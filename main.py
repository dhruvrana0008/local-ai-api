from fastapi import FastAPI
from fastapi.responses import FileResponse
import requests
from pathlib import Path
from database import init_db, save_chat, get_chats, delete_chat
app = FastAPI(title="My Local AI Chatbot")

init_db()

@app.get("/")
def home():
    return FileResponse(Path(__file__).parent / "index.html")

@app.get("/ask")
def ask_ai(question: str):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2:3b",
            "prompt": question,
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()

    answer = response.json().get("response", "")
    save_chat(question, answer)

    return {"answer": answer}

@app.get("/history")
def history():
    return {"chats": [dict(chat) for chat in get_chats()]}
@app.delete("/history/{chat_id}")
def remove_chat(chat_id: int):
    delete_chat(chat_id)
    return {"message": "Chat deleted successfully"}
