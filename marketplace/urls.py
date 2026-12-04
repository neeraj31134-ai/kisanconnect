from django.urls import path
from . import views

app_name = "marketplace"

urlpatterns = [
    path("", views.product_list, name="product_list"),
    path("product/<int:pk>/", views.product_detail, name="product_detail"),
    path("product/<int:pk>/order/", views.place_order, name="place_order"),
    path("sell/new/", views.add_product, name="add_product"),
]
