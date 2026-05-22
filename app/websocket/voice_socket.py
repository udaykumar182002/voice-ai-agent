from app.agents.llm import process_message
from app.agents.tools import handle_tool



async def voice_socket(websocket):

    await websocket.accept()
    print("Voice AI WebSocket Connected")

    while True:

        try:
            # STEP 1: Receive message (TEXT MODE)
            data = await websocket.receive_json()

            user_text = data.get("text")

            if not user_text:
                await websocket.send_json({
                    "status": "error",
                    "message": "No input text received"
                })
                continue

            print("USER TEXT:", user_text)

            # STEP 2: AI intent extraction
            intent_data = await process_message(user_text)

            print("INTENT:", intent_data)

            # STEP 3: Tool execution (booking system)
            result = await handle_tool(intent_data)

            print("TOOL RESULT:", result)

            # STEP 4: Response message
            response_text = result.get("message", "Done")

            # STEP 5: Send response back
            await websocket.send_json({
                "status": "success",
                "text": response_text
            })

        except Exception as e:
            print("ERROR:", str(e))

            await websocket.send_json({
                "status": "error",
                "message": str(e)
            })