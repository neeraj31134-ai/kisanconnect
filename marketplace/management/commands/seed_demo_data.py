import random
from datetime import date, timedelta
from django.core.management.base import BaseCommand
from django.db import transaction
from accounts.models import User, FarmerProfile, BuyerProfile
from marketplace.models import Category, Product


CATEGORIES = [
    ("Grains", "grains", "\U0001F33E"),
    ("Vegetables", "vegetables", "\U0001F345"),
    ("Fruits", "fruits", "\U0001F34E"),
    ("Pulses", "pulses", "\U0001FED8"),
    ("Oilseeds", "oilseeds", "\U0001F33B"),
    ("Spices", "spices", "\U0001F336\uFE0F"),
]

FARMERS = [
    ("ramesh_farmer", "Ramesh", "Patel", "Ujjain", "Madhya Pradesh"),
    ("lakshmi_farmer", "Lakshmi", "Rao", "Belagavi", "Karnataka"),
    ("suresh_farmer", "Suresh", "Yadav", "Nagpur", "Maharashtra"),
    ("meena_farmer", "Meena", "Kumari", "Ludhiana", "Punjab"),
]

BUYERS = [
    ("anita_buyer", "Anita", "Sharma", "Indore", "Madhya Pradesh"),
    ("rohan_buyer", "Rohan", "Mehta", "Nashik", "Maharashtra"),
]

PRODUCTS = [
    ("Wheat", "grains", 24.50, "QUINTAL", 120, "Premium Sharbati wheat, low moisture content, cleaned and graded."),
    ("Basmati Rice", "grains", 68.00, "KG", 500, "Aged basmati rice with long grain and natural aroma."),
    ("Tomato", "vegetables", 18.00, "KG", 300, "Fresh farm tomatoes, hand-picked, ideal for daily retail."),
    ("Onion", "vegetables", 20.50, "KG", 800, "Well-cured red onions with a long shelf life."),
    ("Alphonso Mango", "fruits", 145.00, "DOZEN", 60, "Ratnagiri Alphonso mangoes, naturally ripened."),
    ("Chickpea (Chana)", "pulses", 72.00, "KG", 200, "Kabuli chana, machine-cleaned and sorted for size."),
    ("Mustard Seeds", "oilseeds", 55.50, "KG", 150, "Cold-press quality mustard seeds, high oil content."),
    ("Turmeric", "spices", 88.00, "KG", 90, "Sun-dried turmeric with high curcumin content."),
]


class Command(BaseCommand):
    help = "Seeds demo categories, farmer/buyer accounts and product listings."

    @transaction.atomic
    def handle(self, *args, **options):
        for name, slug, icon in CATEGORIES:
            Category.objects.get_or_create(slug=slug, defaults={"name": name, "icon": icon})
        self.stdout.write(self.style.SUCCESS(f"Categories ready ({Category.objects.count()})."))

        for username, first, last, city, state in FARMERS:
            if not User.objects.filter(username=username).exists():
                user = User.objects.create_user(
                    username=username, password="demoPass123!", first_name=first, last_name=last,
                    email=f"{username}@example.com", role=User.Role.FARMER,
                    phone_number="9999900000", village_or_city=city, state=state, is_verified=True,
                )
                FarmerProfile.objects.create(user=user, land_size_acres=random.uniform(2, 12), primary_crops="Wheat, Onion")

        for username, first, last, city, state in BUYERS:
            if not User.objects.filter(username=username).exists():
                user = User.objects.create_user(
                    username=username, password="demoPass123!", first_name=first, last_name=last,
                    email=f"{username}@example.com", role=User.Role.BUYER,
                    phone_number="9888800000", village_or_city=city, state=state, is_verified=True,
                )
                BuyerProfile.objects.create(user=user, buyer_type=BuyerProfile.BuyerType.RETAILER, business_name=f"{first}'s Store")

        self.stdout.write(self.style.SUCCESS(f"Demo users ready ({User.objects.count()})."))

        farmers = list(User.objects.filter(role=User.Role.FARMER))
        for name, cat_slug, price, unit, qty, desc in PRODUCTS:
            if not Product.objects.filter(name=name).exists():
                Product.objects.create(
                    farmer=random.choice(farmers),
                    category=Category.objects.get(slug=cat_slug),
                    name=name, description=desc, price_per_unit=price, unit=unit,
                    quantity_available=qty, harvest_date=date.today() - timedelta(days=random.randint(1, 20)),
                    location=random.choice(farmers).village_or_city, is_organic=random.choice([True, False]),
                )
        self.stdout.write(self.style.SUCCESS(f"Products ready ({Product.objects.count()})."))
        self.stdout.write(self.style.SUCCESS("Demo data seeded. Login with any demo username above and password: demoPass123!"))
