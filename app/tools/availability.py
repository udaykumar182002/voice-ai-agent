from app.tools.db import appointments

async def check_availability(data):
    doctor = data.get("doctor")

    all_slots = ["10:00 AM", "11:00 AM", "2:00 PM", "4:00 PM"]

    booked = [
        a["slot"] for a in appointments
        if a["doctor"] == doctor and a["status"] != "cancelled"
    ]

    available = [s for s in all_slots if s not in booked]

    return {"status": "success", "available_slots": available}