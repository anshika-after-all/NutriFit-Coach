🌿 NutriFit Coach – AI-Powered Health Assessment & Chat Assistant
Personalized Health Insights + Diet & Workout Plans + Gemini AI Health Chat
📌 1. Problem Statement
Millions of people struggle with understanding their health status based on simple metrics like age, height, weight, BMI, and activity level.
They also need trusted guidance on:
Whether they are underweight, normal, overweight, or obese
What lifestyle risks they may have
How to eat healthier
How to exercise properly
Get consultation when needed

However:
Most tools provide generic suggestions
They don’t give personalized insights
They lack interactive chat support
They don’t combine ML + AI reasoning in one system
NutriFit Coach solves this by providing an AI-powered health assistant using:
Machine Learning (BMI + risk calculation)
Rule-based agents
Google Gemini LLM (AI chat)
Multi-agent architecture

🚀 2. Solution Overview
NutriFit Coach is a multi-agent health platform built using Python, FastAPI, and Google Gemini.
It provides:

✔ BMI calculation
✔ Health risk classification
✔ Personalized diet plan
✔ Personalized workout plan
✔ AI Health Chat powered by Gemini
✔ Session memory (chat + last assessment)

Users can:
Fill a simple form to get a complete health assessment
Ask follow-up questions directly to the Gemini Health Coach
Receive context-aware answers
Continue their conversation using persistent memory

🧠 3. Multi-Agent Architecture
NutriFit Coach is built using a modular agent system:
🟦 Intake Agent
Validates and cleans user inputs
Ensures height, weight, and age are realistic and required for bmi 

🟩 Risk Agent
Computes BMI
Classifies user: underweight / normal / overweight / obese
Assigns risk level: low / medium / high

🟧 Coach Agent (Diet & Workout)
Generates meal plan based on BMI + diet preference
Creates workout plan based on activity level

🟪 Gemini Chat Agent
Provides human-like health Q&A
Uses last health assessment as context
Follows strict safety rules (no medical diagnosis)

🏗️ 4. System Architecture Diagram
                   ┌─────────────────┐
                   │   Frontend UI   │
                   │ (HTML/CSS/JS)   │
                   └───────┬────────┘
                           │
                           ▼
                  ┌──────────────────┐
                  │    FastAPI API   │
                  └──────────────────┘
                           │
          ┌────────────────┼────────────────┐
          ▼                ▼                ▼
 ┌────────────────┐ ┌────────────────┐ ┌───────────────────┐
 │ Intake Agent   │ │ Risk Agent     │ │ Diet/Workout Agent│
 └────────────────┘ └────────────────┘ └───────────────────┘
                           │
                           ▼
               ┌────────────────────┐
               │ Gemini Chat Agent  │
               │ (google-genai SDK) │
               └────────────────────┘
                           │
                           ▼
               ┌────────────────────┐
               │ Session Memory     │
               │ (History + Context)│
               └────────────────────┘

🔧 5. Tech Stack
Backend
FastAPI
Python 3
Google GenAI SDK (google-genai)
Multiprocessing-safe session manager
ML/Risk logic

Frontend
HTML
CSS
JavaScript (fetch API)

📁 6. Folder Structure
healthadvisor/
│
├── backend/
│   ├── app.py
│   ├── agents/
│   │   ├── chat_agent.py
│   │   ├── coach_agent.py
│   │   ├── intake_agent.py
│   │   ├── risk_agent.py
│   │   └── summary_agent.py
│   │
│   ├── evaluation/
│   │   └── eval_scripts.py
│   │
│   ├── memory/
│   │   └── session_store.py
│   │
│   ├── ml/
│   │   ├── bmi_utils.py
│   │   └── risk_model.py
│   │
│   ├── observability/
│   │   └── logging_utils.py
│
├── data/
│   └── sample_health_data.csv
│
├── frontend/
│   ├── index.html
│   ├── main.js
│   └── styles.css
│
├── tests/
│   └── test_agents.py
│
└── README.md

⚙️ 7. Setup Instructions
1️⃣ Clone the repository
git clone <your-repo-url>
cd healthadvisor

2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Set your Gemini API key
Windows PowerShell:
$env:GEMINI_API_KEY="your_api_key_here"

4️⃣ Start FastAPI Backend
uvicorn backend.app:app --reload
Backend will run at:

http://127.0.0.1:8000

5️⃣ Open the frontend
If using VS Code Live Server:

http://127.0.0.1:5500/frontend/index.html

🌐 8. API Endpoints
POST /assess
Run the health assessment pipeline.
Example Request:
{
  "age": 22,
  "height_cm": 160,
  "weight_kg": 46,
  "activity_level": 2,
  "diet_pref": "veg"
}

POST /chat
Ask any health-related question to Gemini.
Example Request:
{
  "question": "How do I gain healthy weight?",
  "session_id": "abc-123"
}

💬 9. Screenshots (Add your own)
/screenshots
    ![alt text](image-1.png)
    ![alt text](image.png)
    ![alt text](image-2.png)

⚠️ 10. Medical Disclaimer
This system does not provide medical advice.
It only offers general wellness guidance.
Users must consult a licensed healthcare professional for medical concerns.

🎉 11. Future Improvements
Add authentication & user accounts
Add calorie tracking
Add charts using Chart.js
Add TensorFlow body composition model
Add long-term profile analytics
Deploy backend to Cloud Run / Render

❤️ 12. Credits
Created by Anshika using:
Python
FastAPI
Google Gemini AI
Custom Multi-agent Architecture