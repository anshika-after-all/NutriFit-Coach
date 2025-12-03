# backend/agents/coach_agent.py
from typing import Dict, Any

def coach_agent(profile: Dict[str, Any], risk_info: Dict[str, Any]) -> Dict[str, str]:
    bmi_cat = risk_info["bmi_category"]
    activity_level = profile.get("activity_level", 2)
    diet_pref = profile.get("diet_pref", "no preference")

    # Very simple rule-based suggestions (LLM can later generate richer text)
    if bmi_cat == "underweight":
        diet = "Increase caloric intake with nutrient-dense foods like nuts, dairy, whole grains, and pulses."
        workout = "Focus on light strength training 2-3x/week and avoid excessive cardio."
    elif bmi_cat == "normal":
        diet = "Maintain a balanced diet: half plate vegetables, a quarter protein, a quarter whole grains."
        workout = "At least 150 minutes/week moderate activity, plus 2 days of light strength training."
    elif bmi_cat == "overweight":
        diet = "Reduce sugary drinks and refined carbs, increase vegetables, lean protein, and fiber."
        workout = "Start with 30 minutes brisk walking 5x/week, and simple bodyweight exercises."
    else:  # obese
        diet = "Focus on portion control, fiber-rich foods, and avoid fried and ultra-processed foods."
        workout = "Begin with low-impact activities like walking or cycling, 20–30 minutes/day, as tolerated."

    # Tiny personalization by diet preference
    if "veg" in diet_pref.lower():
        diet += " Choose plant-based protein sources like lentils, chickpeas, tofu, and paneer."

    return {
        "diet_plan": diet,
        "workout_plan": workout
    }
