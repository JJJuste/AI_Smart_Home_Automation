from fastapi import APIRouter

router = APIRouter()

devices_db = [
    {"id": 1, "name": "Living Room Light", "status": "off"},
    {"id": 2, "name": "Thermostat", "status": "on"},
]

@router.get("/")
def list_devices():
    return devices_db

@router.post("/{device_id}/toggle")
def toggle_device(device_id: int):
    for device in devices_db:
        if device["id"] == device_id:
            device["status"] = "on" if device["status"] == "off" else "off"
            return device
    return {"error": "Device not found"}
