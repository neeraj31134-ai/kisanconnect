from django.urls import path
from . import views

app_name = "advisory"

urlpatterns = [
    path("price-prediction/", views.price_prediction, name="price_prediction"),
    path("crop-advisory/", views.crop_advisory, name="crop_advisory"),
    path("demand-forecast/", views.demand_forecast, name="demand_forecast"),
]
