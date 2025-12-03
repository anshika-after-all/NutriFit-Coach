# backend/ml/risk_model.py
import joblib
import os

MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "models", "risk_model.pkl")

class RiskModel:
    def __init__(self):
        if os.path.exists(MODEL_PATH):
            self.model = joblib.load(MODEL_PATH)
        else:
            self.model = None  # fall back to rule-based if not trained

    def predict_risk(self, age: int, bmi: float, activity_level: int) -> str:
        """
        Returns a simple risk label: 'low', 'medium', 'high'
        """
        if self.model:
            x = [[age, bmi, activity_level]]
            prob = self.model.predict_proba(x)[0][1]  # assume binary for high risk
            if prob < 0.33:
                return "low"
            elif prob < 0.66:
                return "medium"
            else:
                return "high"
        # simple rule-based fallback
        if bmi < 18.5:
            return "medium"  # malnutrition risk
        if bmi >= 30:
            return "high"
        return "low"
