from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user model with a role so the same login works for both
    sides of the marketplace and for platform admins."""

    class Role(models.TextChoices):
        FARMER = "FARMER", "Farmer"
        BUYER = "BUYER", "Buyer"
        ADMIN = "ADMIN", "Admin"

    role = models.CharField(max_length=10, choices=Role.choices, default=Role.BUYER)
    phone_number = models.CharField(max_length=15, blank=True)
    village_or_city = models.CharField(max_length=120, blank=True)
    state = models.CharField(max_length=120, blank=True)
    is_verified = models.BooleanField(default=False)
    date_joined_platform = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"

    @property
    def is_farmer(self):
        return self.role == self.Role.FARMER

    @property
    def is_buyer(self):
        return self.role == self.Role.BUYER


class FarmerProfile(models.Model):
    """Extra agricultural details collected only for farmer accounts."""

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="farmer_profile")
    land_size_acres = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    primary_crops = models.CharField(max_length=255, blank=True, help_text="Comma-separated, e.g. Wheat, Tomato")
    soil_type = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"Farmer profile: {self.user.username}"


class BuyerProfile(models.Model):
    """Extra business details collected only for buyer accounts."""

    class BuyerType(models.TextChoices):
        RETAILER = "RETAILER", "Retailer / Shop"
        RESTAURANT = "RESTAURANT", "Restaurant / Hotel"
        WHOLESALER = "WHOLESALER", "Wholesaler"
        INDIVIDUAL = "INDIVIDUAL", "Individual Household"

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="buyer_profile")
    buyer_type = models.CharField(max_length=20, choices=BuyerType.choices, default=BuyerType.INDIVIDUAL)
    business_name = models.CharField(max_length=150, blank=True)
    typical_order_volume = models.CharField(max_length=100, blank=True, help_text="e.g. 50-100 kg/week")

    def __str__(self):
        return f"Buyer profile: {self.user.username}"
