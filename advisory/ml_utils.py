"""
Lightweight, dependency-free stand-ins for the three ML models this project
is designed around. Each function is written so a real trained model can be
swapped in without touching the views: replace the body of the function with
`model.predict(...)` once you have trained scikit-learn / XGBoost models on
real Agmarknet / crop-recommendation datasets (see README.md for sources).
"""

import random
from datetime import date

# --- 1. Price prediction -----------------------------------------------
# Base prices (INR per kg) approximating Indian mandi averages, used as the
# anchor the mock model perturbs by season and region. Replace this dict
# with a trained XGBoost regressor for production use.
BASE_PRICES = {
    "Wheat": 24, "Rice": 32, "Tomato": 18, "Onion": 20, "Potato": 14,
    "Maize": 19, "Cotton": 62, "Sugarcane": 3.2, "Soybean": 42, "Mustard": 55,
}

SEASON_MULTIPLIER = {"Kharif": 1.05, "Rabi": 0.97, "Zaid": 1.12}


def predict_price(crop: str, region: str, season: str) -> dict:
    base = BASE_PRICES.get(crop, 25)
    multiplier = SEASON_MULTIPLIER.get(season, 1.0)
    region_seed = sum(ord(c) for c in region) % 10 / 100  # deterministic per-region nudge
    predicted = round(base * multiplier * (1 + region_seed), 2)
    low, high = round(predicted * 0.9, 2), round(predicted * 1.12, 2)
    return {
        "crop": crop, "region": region, "season": season,
        "predicted_price": predicted, "price_range_low": low, "price_range_high": high,
        "confidence": random.choice([82, 85, 88, 91]),
    }


# --- 2. Crop advisory ----------------------------------------------------
# A compact rule table approximating a trained classifier's decision surface.
# Replace with a real classifier trained on the Kaggle Crop Recommendation
# dataset (N, P, K, temperature, humidity, pH, rainfall -> crop label).
CROP_RULES = [
    {"soil": "Loamy", "season": "Kharif", "crops": ["Rice", "Maize", "Soybean"]},
    {"soil": "Loamy", "season": "Rabi", "crops": ["Wheat", "Mustard", "Chickpea"]},
    {"soil": "Sandy", "season": "Kharif", "crops": ["Groundnut", "Bajra", "Cotton"]},
    {"soil": "Sandy", "season": "Rabi", "crops": ["Mustard", "Barley", "Gram"]},
    {"soil": "Clayey", "season": "Kharif", "crops": ["Rice", "Sugarcane", "Jute"]},
    {"soil": "Clayey", "season": "Rabi", "crops": ["Wheat", "Lentil", "Pea"]},
    {"soil": "Black", "season": "Kharif", "crops": ["Cotton", "Soybean", "Sugarcane"]},
    {"soil": "Black", "season": "Rabi", "crops": ["Wheat", "Sorghum", "Sunflower"]},
]


def recommend_crops(soil_type: str, season: str, rainfall_mm: float) -> list:
    matches = [r for r in CROP_RULES if r["soil"] == soil_type and r["season"] == season]
    crops = matches[0]["crops"] if matches else ["Wheat", "Maize", "Mustard"]
    results = []
    for i, crop in enumerate(crops):
        rain_fit = 90 - abs(rainfall_mm - 800) / 20
        confidence = max(55, min(97, round(rain_fit - i * 4)))
        results.append({
            "crop": crop,
            "confidence": confidence,
            "expected_yield": f"{round(2.2 + i * 0.4, 1)} tonnes/acre",
            "expected_profit_per_acre": f"Rs {18000 + i * 3000:,}",
        })
    return sorted(results, key=lambda r: -r["confidence"])


# --- 3. Demand forecasting ------------------------------------------------
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def forecast_demand(crop: str, region: str) -> dict:
    current_month = date.today().month - 1
    seed = sum(ord(c) for c in crop + region)
    series = []
    for i in range(6):
        month_index = (current_month + i) % 12
        wave = 100 + 25 * ((seed + i * 7) % 10 - 5) / 5
        series.append({"month": MONTHS[month_index], "demand_index": round(wave, 1)})
    trend = "rising" if series[-1]["demand_index"] > series[0]["demand_index"] else "falling"
    change_pct = round(((series[-1]["demand_index"] - series[0]["demand_index"]) / series[0]["demand_index"]) * 100, 1)
    return {"crop": crop, "region": region, "series": series, "trend": trend, "change_pct": change_pct}
