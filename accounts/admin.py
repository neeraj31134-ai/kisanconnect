from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, FarmerProfile, BuyerProfile


class KisanUserAdmin(UserAdmin):
    list_display = ("username", "email", "first_name", "last_name", "role", "village_or_city", "is_verified")
    list_filter = ("role", "is_verified", "state")
    fieldsets = UserAdmin.fieldsets + (
        ("KisanConnect details", {"fields": ("role", "phone_number", "village_or_city", "state", "is_verified")}),
    )


admin.site.register(User, KisanUserAdmin)
admin.site.register(FarmerProfile)
admin.site.register(BuyerProfile)
