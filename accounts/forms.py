from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User, FarmerProfile, BuyerProfile


class SignUpForm(UserCreationForm):
    """Single signup form that branches into a FarmerProfile or BuyerProfile
    depending on the role selected, so onboarding stays one step."""

    first_name = forms.CharField(max_length=100, required=True)
    last_name = forms.CharField(max_length=100, required=True)
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(choices=[(User.Role.FARMER, "Farmer"), (User.Role.BUYER, "Buyer")], widget=forms.RadioSelect)
    phone_number = forms.CharField(max_length=15, required=True)
    village_or_city = forms.CharField(max_length=120, required=True, label="Village / City")
    state = forms.CharField(max_length=120, required=True)

    # Farmer-only optional fields
    land_size_acres = forms.DecimalField(required=False, min_value=0, label="Land size (acres)")
    primary_crops = forms.CharField(max_length=255, required=False, help_text="Comma-separated, e.g. Wheat, Tomato, Onion")

    # Buyer-only optional fields
    buyer_type = forms.ChoiceField(choices=BuyerProfile.BuyerType.choices, required=False)
    business_name = forms.CharField(max_length=150, required=False)

    class Meta:
        model = User
        fields = [
            "username", "first_name", "last_name", "email", "role",
            "phone_number", "village_or_city", "state",
            "password1", "password2",
        ]

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        user.email = self.cleaned_data["email"]
        user.role = self.cleaned_data["role"]
        user.phone_number = self.cleaned_data["phone_number"]
        user.village_or_city = self.cleaned_data["village_or_city"]
        user.state = self.cleaned_data["state"]
        if commit:
            user.save()
            if user.role == User.Role.FARMER:
                FarmerProfile.objects.create(
                    user=user,
                    land_size_acres=self.cleaned_data.get("land_size_acres") or 0,
                    primary_crops=self.cleaned_data.get("primary_crops", ""),
                )
            else:
                BuyerProfile.objects.create(
                    user=user,
                    buyer_type=self.cleaned_data.get("buyer_type") or BuyerProfile.BuyerType.INDIVIDUAL,
                    business_name=self.cleaned_data.get("business_name", ""),
                )
        return user


class StyledAuthenticationForm(AuthenticationForm):
    """Wraps the built-in login form purely to attach CSS classes cleanly."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({"class": "field-input"})
