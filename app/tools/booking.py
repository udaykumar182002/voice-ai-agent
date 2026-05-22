from datetime import datetime
from app.tools.db import appointments

async def book_appointment(data):
    doctor = data.get("doctor")
    slot = data.get("slot")

    appointment = {
        "doctor": doctor,
        "slot": slot,
        "status": "confirmed",
        "created_at": datetime.utcnow().isoformat()
    }

    appointments.append(appointment)

    return {"status": "success", "message": "Booked"}