from fastapi import APIRouter
from datetime import datetime

router = APIRouter()

automation_rules = []

@router.post("/add")
def add_rule(rule: dict):
    rule["created_at"] = datetime.now().isoformat()
    automation_rules.append(rule)
    return {"message": "Rule added", "rule": rule}

@router.get("/")
def list_rules():
    return automation_rules
