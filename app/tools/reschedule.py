from app.tools.db import appointments

async def reschedule_appointment(data):
    doctor = data.get("doctor")
    old_slot = data.get("old_slot")
    new_slot = data.get("slot")

    for appt in appointments:
        if appt["doctor"] == doctor and appt["slot"] == old_slot:
            appt["slot"] = new_slot
            appt["status"] = "rescheduled"
            return {"status": "success", "message": "Rescheduled"}

    return {"status": "failed", "message": "Not found"}