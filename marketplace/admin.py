from django.contrib import admin
from .models import Category, Product, Order, Review


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "icon")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "farmer", "category", "price_per_unit", "unit", "quantity_available", "is_available")
    list_filter = ("category", "is_available", "is_organic")
    search_fields = ("name", "farmer__username", "location")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "product", "buyer", "quantity", "total_price", "status", "created_at")
    list_filter = ("status",)


admin.site.register(Review)
