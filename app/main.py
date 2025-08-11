from fastapi import FastAPI
from app.routes import devices, automation

app = FastAPI(title="AI Smart Home Automation")

app.include_router(devices.router, prefix="/devices", tags=["Devices"])
app.include_router(automation.router, prefix="/automation", tags=["Automation"])

@app.get("/")
def root():
    return {"message": "Welcome to AI Smart Home Automation API"}
