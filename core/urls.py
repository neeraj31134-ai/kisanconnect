from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("how-it-works/", views.how_it_works, name="how_it_works"),
    path("for-farmers/", views.for_farmers, name="for_farmers"),
    path("for-buyers/", views.for_buyers, name="for_buyers"),
    path("testimonials/", views.testimonials, name="testimonials"),
    path("faq/", views.faq, name="faq"),
    path("contact/", views.contact, name="contact"),
]
