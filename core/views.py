from django.contrib import messages
from django.shortcuts import render, redirect
from marketplace.models import Product, Category


def home(request):
    featured_products = Product.objects.filter(is_available=True).select_related("farmer")[:6]
    categories = Category.objects.all()[:6]
    return render(request, "core/home.html", {
        "featured_products": featured_products,
        "categories": categories,
    })


def about(request):
    return render(request, "core/about.html")


def how_it_works(request):
    return render(request, "core/how_it_works.html")


def for_farmers(request):
    return render(request, "core/for_farmers.html")


def for_buyers(request):
    return render(request, "core/for_buyers.html")


def testimonials(request):
    return render(request, "core/testimonials.html")


def faq(request):
    return render(request, "core/faq.html")


def contact(request):
    if request.method == "POST":
        messages.success(request, "Thanks for reaching out — our team will respond within 24 hours.")
        return redirect("core:contact")
    return render(request, "core/contact.html")
