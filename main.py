from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from services import (
    get_environment_data,
    analyze_risk,
    generate_advice,
    generate_heatmap,
    generate_trend
)
from auth import router as auth_router
import google.generativeai as genai

# 🔐 Gemini setup
genai.configure(api_key="YOUR_GEMINI_API_KEY")

def get_model():
    try:
        return genai.GenerativeModel("gemini-pro")
    except Exception:
        return None

app = FastAPI(title="AirCare AI")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Auth Routes
app.include_router(auth_router, prefix="/auth")

@app.get("/")
def home():
    return {"message": "AirCare AI Backend Running"}

# 🌍 ENVIRONMENT ANALYSIS
@app.get("/analyze")
def analyze(lat: float, lon: float):

    temp, humidity, aqi, pollutants = get_environment_data(lat, lon)

    risks = analyze_risk(temp, humidity, aqi)
    advice = generate_advice(risks)

    return {
        "environment": {
            "temperature": temp,
            "humidity": humidity,
            "aqi": aqi
        },
        "risks": risks,
        "advice": advice
    }

# 🗺 HEATMAP
@app.get("/heatmap")
def heatmap(lat: float, lon: float):
    return {"data": generate_heatmap(lat, lon)}

# 📈 POLLUTION TREND
@app.get("/trend")
def trend(lat: float, lon: float):
    return {"trend": generate_trend(lat, lon)}

# 🤖 AI HEALTH ASSISTANT
@app.post("/assistant")
def assistant(prompt: str, lat: float = 0, lon: float = 0):

    model = get_model()

    if not model:
        return {"reply": "AI service unavailable"}

    temp, humidity, aqi, _ = get_environment_data(lat, lon)

    try:
        response = model.generate_content(f"""
        Temperature: {temp}
        Humidity: {humidity}
        AQI: {aqi}

        User: {prompt}
        """)

        return {"reply": response.text}

    except Exception:
        return {"reply": "AI error occurred"}

# 🔔 PUSH NOTIFICATION SIMULATION
@app.get("/alerts")
def alerts(lat: float, lon: float):

    temp, humidity, aqi, _ = get_environment_data(lat, lon)

    notifications = []

    if aqi > 3:
        notifications.append("⚠️ High pollution detected")

    if temp > 35:
        notifications.append("🔥 Heat stroke risk")

    if humidity > 70:
        notifications.append("🦟 Malaria risk")

    return {"alerts": notifications}


@app.post("/save")
async def save_data(data: dict):
    response = supabase.table("aircare_logs").insert(data).execute()
    return response.data