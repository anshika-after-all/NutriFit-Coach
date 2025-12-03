# backend/agents/risk_agent.py
from typing import Dict, Any
from backend.ml.bmi_utils import calculate_bmi, bmi_category
from backend.ml.risk_model import RiskModel

risk_model = RiskModel()

def risk_agent(cleaned_data: Dict[str, Any]) -> Dict[str, Any]:
    bmi = calculate_bmi(cleaned_data["weight_kg"], cleaned_data["height_cm"])
    bmi_cat = bmi_category(bmi)
    risk = risk_model.predict_risk(cleaned_data["age"], bmi, cleaned_data["activity_level"])

    return {
        "bmi": round(bmi, 2),
        "bmi_category": bmi_cat,
        "risk_level": risk
    }
