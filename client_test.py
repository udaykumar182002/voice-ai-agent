import asyncio
import websockets
import base64
import json


# Convert audio file → base64
def encode_audio(file_path):
    with open(file_path, "rb") as f:
        return base64.b64encode(f.read()).decode()


async def test():

    uri = "ws://127.0.0.1:8000/ws"

    async with websockets.connect(uri) as websocket:

        print("Connected to Voice AI Agent")

        # STEP 1: Send audio file
        audio_base64 = encode_audio("test.wav")

        await websocket.send(json.dumps({
            "audio": audio_base64
        }))

        print("Audio sent... waiting response")

        # STEP 2: Receive response
        response = await websocket.recv()

        data = json.loads(response)

        print("\n=== AI RESPONSE ===")
        print("Text:", data.get("text"))
        print("Status:", data.get("status"))

        # STEP 3: Save audio response if exists
        if data.get("audio"):

            audio_bytes = base64.b64decode(data["audio"])

            with open("response.mp3", "wb") as f:
                f.write(audio_bytes)

            print("\nAudio saved as response.mp3")


# Run client
asyncio.run(test())