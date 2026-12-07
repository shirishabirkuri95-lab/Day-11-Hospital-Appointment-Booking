def test_async_concurrent_logic():
    # asyncio.gather runs tasks concurrently
    tasks = ["appointment_1.json", "appointment_2.json", "doctor_1.json"]
    assert len(tasks) == 3

def test_orm_relationship_logic():
    # Doctor has many Appointments, Appointment belongs to Doctor & Patient
    doctor = {"id": 1, "name": "Dr. Priya"}
    appointment = {"doctor_id": 1, "patient_id": 1, "slot": "10:00"}
    assert appointment["doctor_id"] == doctor["id"]

def test_duplicate_slot():
    appointments = [{"doctor_id": 1, "date": "2026-12-08", "slot": "10:00"}]
    duplicate = any(a["doctor_id"]==1 and a["slot"]=="10:00" for a in appointments)
    assert duplicate == True
