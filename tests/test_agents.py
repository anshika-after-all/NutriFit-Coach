# tests/test_agents.py

from backend.ml.bmi_utils import calculate_bmi, bmi_category
from backend.agents.risk_agent import risk_agent
from backend.agents.coach_agent import coach_agent


def test_bmi():
    bmi = calculate_bmi(70, 170)
    assert round(bmi, 1) == 24.2  # around normal
    assert bmi_category(bmi) == "normal"


def test_risk_agent():
    cleaned = {
        "age": 30,
        "height_cm": 170,
        "weight_kg": 90,
        "activity_level": 1,
        "diet_pref": "no preference",
    }
    info = risk_agent(cleaned)
    assert "bmi" in info
    assert "bmi_category" in info
    assert "risk_level" in info


def test_coach_agent():
    profile = {
        "age": 30,
        "height_cm": 170,
        "weight_kg": 90,
        "activity_level": 1,
        "diet_pref": "veg",
    }
    risk_info = {"bmi_category": "overweight", "bmi": 31, "risk_level": "high"}
    plans = coach_agent(profile, risk_info)
    assert "diet_plan" in plans
    assert "workout_plan" in plans
