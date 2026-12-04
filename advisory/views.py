from django.shortcuts import render
from . import ml_utils

CROPS = list(ml_utils.BASE_PRICES.keys())
SEASONS = list(ml_utils.SEASON_MULTIPLIER.keys())
SOIL_TYPES = ["Loamy", "Sandy", "Clayey", "Black"]
REGIONS = ["Indore", "Nashik", "Ludhiana", "Coimbatore", "Guntur", "Nagpur", "Kanpur", "Jaipur"]


def price_prediction(request):
    result = None
    if request.method == "POST":
        result = ml_utils.predict_price(
            crop=request.POST.get("crop"),
            region=request.POST.get("region"),
            season=request.POST.get("season"),
        )
    return render(request, "advisory/price_prediction.html", {
        "crops": CROPS, "seasons": SEASONS, "regions": REGIONS, "result": result,
    })


def crop_advisory(request):
    results = None
    if request.method == "POST":
        results = ml_utils.recommend_crops(
            soil_type=request.POST.get("soil_type"),
            season=request.POST.get("season"),
            rainfall_mm=float(request.POST.get("rainfall_mm", 800) or 800),
        )
    return render(request, "advisory/crop_advisory.html", {
        "soil_types": SOIL_TYPES, "seasons": SEASONS, "results": results,
    })


def demand_forecast(request):
    forecast = None
    if request.method == "POST":
        forecast = ml_utils.forecast_demand(
            crop=request.POST.get("crop"),
            region=request.POST.get("region"),
        )
    return render(request, "advisory/demand_forecast.html", {
        "crops": CROPS, "regions": REGIONS, "forecast": forecast,
    })
