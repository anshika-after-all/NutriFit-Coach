const form = document.getElementById("healthForm");
const resultBox = document.getElementById("result");

let currentSessionId = null;
const API_URL = "http://127.0.0.1:8000/assess";

form.addEventListener("submit", async (e) => {
  e.preventDefault();

  resultBox.innerHTML = "<p>Processing...</p>";

  const formData = new FormData(form);
  const payload = {
    age: Number(formData.get("age")),
    height_cm: Number(formData.get("height_cm")),
    weight_kg: Number(formData.get("weight_kg")),
    activity_level: Number(formData.get("activity_level")),
    diet_pref: formData.get("diet_pref"),
    session_id: currentSessionId,
  };

  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    const data = await res.json();

    if (data.session_id) currentSessionId = data.session_id;

    if (data.errors) {
      resultBox.innerHTML = `
        <div class="box error">
          <h3>⚠️ Errors Found</h3>
          <p>${data.errors.join("<br>")}</p>
        </div>`;
      return;
    }

    resultBox.innerHTML = `
      <div class="box">
        <h3>📊 BMI Result</h3>
        <p><strong>BMI:</strong> ${data.bmi}</p>
        <p><strong>Category:</strong> ${data.bmi_category}</p>
      </div>

      <div class="box">
        <h3>⚠️ Risk Level</h3>
        <p><strong>${data.risk_level.toUpperCase()}</strong></p>
        <p>${data.risk_explanation}</p>
      </div>

      <div class="box">
        <h3>🍽️ Diet Plan</h3>
        <p>${data.diet_plan}</p>
      </div>

      <div class="box">
        <h3>🏋️ Workout Plan</h3>
        <p>${data.workout_plan}</p>
      </div>
    `;
  } catch (err) {
    resultBox.innerHTML = `<div class="box error">❌ Unable to contact backend.</div>`;
    console.error(err);
  }
});

// ---------- GEMINI HEALTH CHAT ----------

const chatForm = document.getElementById("chatForm");
const chatAnswerBox = document.getElementById("chatAnswer");

if (chatForm) {
  chatForm.addEventListener("submit", async (e) => {
    e.preventDefault();

    const questionInput = document.getElementById("chatQuestion");
    const question = questionInput.value.trim();
    if (!question) return;

    chatAnswerBox.innerHTML = "<p>Thinking...</p>";

    try {
      const res = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          question,
          session_id: currentSessionId, // reuse the same session if available
        }),
      });

      const data = await res.json();

      if (data.session_id) {
        currentSessionId = data.session_id;
      }

      chatAnswerBox.innerHTML = `
        <div class="box">
          <h3>🤖 NutriFit AI says:</h3>
          <p>${data.answer.replace(/\n/g, "<br>")}</p>
          <p style="margin-top:8px; font-size:12px; color:#6b7280;">
            ${data.disclaimer}
          </p>
        </div>
      `;
    } catch (err) {
      console.error(err);
      chatAnswerBox.innerHTML = `<p style="color:red;">Error contacting AI coach.</p>`;
    }
  });
}

