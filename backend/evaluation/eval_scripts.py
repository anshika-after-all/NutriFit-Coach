# backend/evaluation/eval_scripts.py

from backend.ml.bmi_utils import calculate_bmi, bmi_category
from backend.ml.risk_model import risk_model


def quick_eval():
    """
    Very basic evaluation: run a few sample profiles and print outputs.
    """
    samples = [
        {"age": 18, "height_cm": 160, "weight_kg": 45, "activity_level": 2},
        {"age": 25, "height_cm": 170, "weight_kg": 65, "activity_level": 2},
        {"age": 35, "height_cm": 165, "weight_kg": 90, "activity_level": 1},
    ]

    for s in samples:
        bmi = calculate_bmi(s["weight_kg"], s["height_cm"])
        cat = bmi_category(bmi)
        risk = risk_model.predict_risk_label(s["age"], bmi, s["activity_level"])
        print(
            f"Age={s['age']}, H={s['height_cm']}, W={s['weight_kg']} -> "
            f"BMI={bmi:.2f} ({cat}), Risk={risk}"
        )


if __name__ == "__main__":
    quick_eval()
