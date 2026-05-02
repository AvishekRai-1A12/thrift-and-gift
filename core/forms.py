from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Product, Order, Profile


class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=20, required=False)
    address = forms.CharField(widget=forms.Textarea(attrs={"rows": 3}), required=False)

    class Meta(UserCreationForm.Meta):
        fields = UserCreationForm.Meta.fields + ("email",)

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
            profile = user.profile
            profile.phone = self.cleaned_data["phone"]
            profile.address = self.cleaned_data["address"]
            profile.save()
        return user


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            "name",
            "category",
            "description",
            "price",
            "image",
            "condition",
            "quantity",
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
        }


class DonationForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["name", "category", "description", "image", "condition", "quantity"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
        }

    def save(self, commit=True):
        product = super().save(commit=False)
        product.price = 0
        product.is_donation = True
        if commit:
            product.save()
        return product


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ["full_name", "phone", "address", "quantity"]
        widgets = {
            "address": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update(
                {
                    "class": "w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-indigo-500 outline-none transition-all"
                }
            )
