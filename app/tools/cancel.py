from app.tools.db import appointments

async def cancel_appointment(data):
    doctor = data.get("doctor")
    slot = data.get("slot")

    for appt in appointments:
        if appt["doctor"] == doctor and appt["slot"] == slot:
            appt["status"] = "cancelled"
            return {"status": "success", "message": "Cancelled"}

    return {"status": "failed", "message": "Not found"}