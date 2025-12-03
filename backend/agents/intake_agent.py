# backend/agents/intake_agent.py
from typing import Dict, Any

def intake_agent(user_input: Dict[str, Any]) -> Dict[str, Any]:
    """
    Validates and normalizes user input. In a real system, this would be LLM-powered.
    """
    cleaned = {}

    # Required fields
    cleaned["age"] = int(user_input.get("age", 0))
    cleaned["height_cm"] = float(user_input.get("height_cm", 0))
    cleaned["weight_kg"] = float(user_input.get("weight_kg", 0))

    # Optional fields
    cleaned["activity_level"] = int(user_input.get("activity_level", 2))  # 1 low, 2 medium, 3 high
    cleaned["diet_pref"] = user_input.get("diet_pref", "no preference")

    # Simple validations (you can add more)
    errors = []
    if cleaned["age"] <= 0:
        errors.append("Age must be positive.")
    if cleaned["height_cm"] <= 0:
        errors.append("Height must be positive.")
    if cleaned["weight_kg"] <= 0:
        errors.append("Weight must be positive.")

    return {"cleaned": cleaned, "errors": errors}
