from django.contrib import admin
from .models import Profile, Category, Product, Order


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "phone", "address")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "seller",
        "category",
        "price",
        "is_donation",
        "is_sold",
        "created_at",
    )
    list_filter = ("is_donation", "is_sold", "category", "condition")
    search_fields = ("name", "description")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "product", "buyer", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("full_name", "phone", "address")
