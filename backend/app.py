# backend/app.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from backend.memory.session_store import SessionStore
from backend.agents.intake_agent import intake_agent
from backend.agents.risk_agent import risk_agent
from backend.agents.coach_agent import coach_agent

app = FastAPI(title="NutriFit Guardian")

origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["*"],
    allow_headers=["*"],
)

session_store = SessionStore()

class HealthInput(BaseModel):
    age: int
    height_cm: float
    weight_kg: float
    activity_level: int = 2
    diet_pref: str = "no preference"
    session_id: str | None = None

@app.post("/assess")
def assess_health(data: HealthInput):
    # Session management
    sid = data.session_id or session_store.create_session()

    intake_result = intake_agent(data.dict())
    if intake_result["errors"]:
        return {"session_id": sid, "errors": intake_result["errors"]}

    cleaned = intake_result["cleaned"]
    risk_info = risk_agent(cleaned)
    plans = coach_agent(cleaned, risk_info)

    # Save in session
    session_store.update(sid, "profile", cleaned)
    session_store.update(sid, "last_assessment", {**risk_info, **plans})

    return {
        "session_id": sid,
        "bmi": risk_info["bmi"],
        "bmi_category": risk_info["bmi_category"],
        "risk_level": risk_info["risk_level"],
        "diet_plan": plans["diet_plan"],
        "workout_plan": plans["workout_plan"],
        "disclaimer": "This tool is for educational purposes only and not a substitute for professional medical advice."
    }
