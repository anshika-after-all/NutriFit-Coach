# backend/risk_model.py

import os
import pandas as pd
from sklearn.linear_model import LogisticRegression


class RiskModel:
    def __init__(self):
        # data/sample_health_data.csv (go one level up from backend/)
        base_dir = os.path.dirname(os.path.dirname(__file__))
        data_path = os.path.join(base_dir, "data", "sample_health_data.csv")

        if not os.path.exists(data_path):
            print("WARNING: sample_health_data.csv not found. Using rule-based fallback.")
            self.model = None
            return

        df = pd.read_csv(data_path)
        X = df[["age", "bmi", "activity_level"]]
        y = df["high_risk"]

        self.model = LogisticRegression()
        self.model.fit(X, y)

    def predict_risk_label(self, age: int, bmi: float, activity_level: int) -> str:
        """
        Returns a simple risk label: 'low', 'medium', 'high'
        """
        if self.model is not None:
            x = [[age, bmi, activity_level]]
            prob = self.model.predict_proba(x)[0][1]  # probability of high_risk = 1
            if prob < 0.33:
                return "low"
            elif prob < 0.66:
                return "medium"
            else:
                return "high"

        # Fallback if model is not trained
        if bmi < 18.5:
            return "medium"        # malnutrition risk
        if bmi >= 30:
            return "high"
        return "low"


# Create a global singleton instance
risk_model = RiskModel()
