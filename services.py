import random

def get_environment_data(lat, lon):
    # 🔥 MOCK DATA (replace with API later)
    temp = random.randint(25, 40)
    humidity = random.randint(50, 90)
    aqi = random.randint(1, 5)

    pollutants = {
        "pm2_5": random.uniform(10, 100),
        "co": random.uniform(0.5, 2.0)
    }

    return temp, humidity, aqi, pollutants


def analyze_risk(temp, humidity, aqi):

    risks = {
        "air_quality": "Low",
        "heat_stroke": "Low",
        "malaria": "Low"
    }

    if aqi >= 4:
        risks["air_quality"] = "High"
    elif aqi == 3:
        risks["air_quality"] = "Medium"

    if temp >= 40:
        risks["heat_stroke"] = "High"
    elif temp >= 30:
        risks["heat_stroke"] = "Medium"

    if humidity >= 70:
        risks["malaria"] = "High"
    elif humidity >= 60:
        risks["malaria"] = "Medium"

    return risks


def generate_advice(risks):

    advice = []

    if risks["air_quality"] == "High":
        advice.append("Wear a mask and avoid outdoor exposure")

    if risks["heat_stroke"] == "High":
        advice.append("Stay hydrated and avoid sun")

    if risks["malaria"] == "High":
        advice.append("Use mosquito nets and repellents")

    if not advice:
        advice.append("Conditions are safe")

    return advice


# 🌍 HEATMAP DATA
def generate_heatmap(lat, lon):

    points = []

    for _ in range(100):
        points.append([
            lat + random.uniform(-0.02, 0.02),
            lon + random.uniform(-0.02, 0.02),
            random.uniform(0.2, 1.0)
        ])

    return points


# 📈 TREND DATA
def generate_trend(lat, lon):

    return [
        {"day": "Mon", "aqi": random.randint(1, 5)},
        {"day": "Tue", "aqi": random.randint(1, 5)},
        {"day": "Wed", "aqi": random.randint(1, 5)},
        {"day": "Thu", "aqi": random.randint(1, 5)},
        {"day": "Fri", "aqi": random.randint(1, 5)},
    ]