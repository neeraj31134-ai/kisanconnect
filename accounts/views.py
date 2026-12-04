from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib import messages
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import SignUpForm, StyledAuthenticationForm
from marketplace.models import Product, Order


class SignUpView(CreateView):
    form_class = SignUpForm
    template_name = "accounts/signup.html"
    success_url = reverse_lazy("accounts:dashboard")

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        messages.success(self.request, f"Welcome to KisanConnect, {self.object.first_name}! Your account is ready.")
        return response


class KisanLoginView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = StyledAuthenticationForm
    redirect_authenticated_user = True

    def form_valid(self, form):
        messages.success(self.request, "Logged in successfully. Good to see you again.")
        return super().form_valid(form)


class KisanLogoutView(LogoutView):
    next_page = reverse_lazy("core:home")


@login_required
def dashboard(request):
    user = request.user
    context = {"user": user}
    if user.is_farmer:
        products = Product.objects.filter(farmer=user).order_by("-created_at")
        orders = Order.objects.filter(product__farmer=user).order_by("-created_at")[:10]
        context.update({
            "products": products,
            "orders": orders,
            "total_listings": products.count(),
            "active_listings": products.filter(is_available=True).count(),
        })
        return render(request, "accounts/dashboard_farmer.html", context)
    else:
        orders = Order.objects.filter(buyer=user).order_by("-created_at")
        context.update({"orders": orders, "total_orders": orders.count()})
        return render(request, "accounts/dashboard_buyer.html", context)
