from fastapi import FastAPI, WebSocket
from app.websocket.voice_socket import voice_socket

app = FastAPI()

@app.get("/")
def home():
    return {"status": "Voice AI Agent Running"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await voice_socket(websocket)