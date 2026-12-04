from django.urls import path
from . import views

app_name = "accounts"

urlpatterns = [
    path("signup/", views.SignUpView.as_view(), name="signup"),
    path("login/", views.KisanLoginView.as_view(), name="login"),
    path("logout/", views.KisanLogoutView.as_view(), name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
]
