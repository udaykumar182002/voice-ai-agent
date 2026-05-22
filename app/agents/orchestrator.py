from app.tools.booking import book_appointment
from app.tools.cancel import cancel_appointment
from app.tools.reschedule import reschedule_appointment
from app.tools.availability import check_availability


async def handle_tool(intent_data):

    if not isinstance(intent_data, dict):
        return {"status": "error", "message": "Invalid intent format"}

    intent = intent_data.get("intent")

    if not intent:
        return {"status": "error", "message": "Intent missing"}

    # ROUTER (AI → TOOL mapping)

    if intent == "book":
        return await book_appointment(intent_data)

    if intent == "cancel":
        return await cancel_appointment(intent_data)

    if intent == "reschedule":
        return await reschedule_appointment(intent_data)

    if intent == "check":
        return await check_availability(intent_data)

    return {
        "status": "error",
        "message": f"Unknown intent: {intent}"
    }