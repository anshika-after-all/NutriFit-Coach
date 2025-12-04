# backend/app.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from backend.agents.chat_agent import ask_health_ai 
from backend.memory.session_store import SessionStore
from backend.agents.intake_agent import intake_agent
from backend.agents.risk_agent import risk_agent
from backend.agents.coach_agent import coach_agent

app = FastAPI(title="NutriFit Coach")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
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


class ChatInput(BaseModel):
    question: str
    session_id: str | None = None


# Risk Level Meaning
RISK_EXPLANATIONS = {
    "low": "You are generally in a healthy range. Continue maintaining balanced eating and regular physical activity.",
    "medium": "There may be some lifestyle risk factors. Improving diet and increasing activity can help prevent health issues.",
    "high": "There is a higher risk of health complications. Please consider seeking professional medical guidance."
}


@app.post("/assess")
def assess_health(data: HealthInput):
    # Create or continue session
    sid = data.session_id or session_store.create_session()

    # Agent 1 — Input validation
    intake_result = intake_agent(data.dict())
    if intake_result["errors"]:
        return {
            "session_id": sid,
            "errors": intake_result["errors"]
        }

    cleaned = intake_result["cleaned"]

    # Agent 2 — Health risk calculation
    risk_info = risk_agent(cleaned)

    # Agent 3 — Diet + workout recommendations
    plans = coach_agent(cleaned, risk_info)

    # Add explanation for the risk level
    risk_explanation = RISK_EXPLANATIONS.get(
        risk_info["risk_level"],
        "No explanation available."
    )

    # Save last session info
    session_store.update(
        sid,
        "last_assessment",
        {**risk_info, **plans, "risk_explanation": risk_explanation}
    )

    # Final response to frontend
    return {
        "session_id": sid,
        "bmi": risk_info["bmi"],
        "bmi_category": risk_info["bmi_category"],
        "risk_level": risk_info["risk_level"],
        "risk_explanation": risk_explanation,
        "diet_plan": plans["diet_plan"],
        "workout_plan": plans["workout_plan"],
        "disclaimer": "This tool is for educational purposes only and not a substitute for professional medical advice."
    }


# -----------------------------
# CHAT ENDPOINT (FIXED INDENTATION)
# -----------------------------
@app.post("/chat")
def chat_with_gemini(data: ChatInput):
    # Ensure session exists
    sid = data.session_id or session_store.create_session()
    session_data = session_store.get(sid)

    # Ask Gemini
    answer = ask_health_ai(
        question=data.question,
        session_data=session_data
    )

    # Save chat history
    session_store.append_history(
        sid,
        user_msg=data.question,
        assistant_msg=answer
    )

    return {
        "session_id": sid,
        "answer": answer,
        "disclaimer": "This AI coach provides general wellness guidance only and is not a substitute for professional medical advice or diagnosis."
    }
