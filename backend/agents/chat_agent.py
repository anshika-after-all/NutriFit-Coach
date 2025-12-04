# backend/agents/chat_agent.py

import os
from typing import Dict, Any, List

from google import genai

from dotenv import load_dotenv
load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_NAME = "gemini-2.0-flash"   # OK for your SDK


SYSTEM_PROMPT = """
You are NutriFit Coach, a friendly wellness assistant.

Rules:
- You do NOT diagnose diseases.
- You ONLY give general healthy habit suggestions.
- If serious symptoms appear, advise seeing a doctor.
"""


def build_messages(
    question: str,
    last_assessment: Dict[str, Any] | None,
    history: List[Dict[str,str]] | None
) -> List[str]:

    messages = []

    # System instruction
    messages.append(SYSTEM_PROMPT)

    # Include last health assessment context
    if last_assessment:
        text = (
            "User Health Summary:\n"
            f"• BMI: {last_assessment.get('bmi')}\n"
            f"• Category: {last_assessment.get('bmi_category')}\n"
            f"• Risk Level: {last_assessment.get('risk_level')}\n"
        )
        messages.append(text)

    # Include chat history
    if history:
        for turn in history:
            messages.append("User: " + turn["user"])
            messages.append("Coach: " + turn["assistant"])

    # Current question
    messages.append("User: " + question)

    return messages


def ask_health_ai(question: str, session_data: Dict[str, Any] | None = None) -> str:

    last_assessment = session_data.get("last_assessment") if session_data else None
    history = session_data.get("history") if session_data else None

    contents = build_messages(question, last_assessment, history)

    # 🔥 Your SDK accepts only a list of strings
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=contents
    )

    return response.text or "I couldn't generate a response."
