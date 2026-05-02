from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path("", views.home, name="home"),
    path("shop/", views.shop, name="shop"),
    path("donations/", views.donations, name="donations"),
    path("product/<int:pk>/", views.product_detail, name="product_detail"),
    path("sell/", views.sell_product, name="sell_product"),
    path("donate/", views.donate_product, name="donate_product"),
    path("order/<int:pk>/", views.place_order, name="place_order"),
    # Dashboards
    path("dashboard/seller/", views.seller_dashboard, name="seller_dashboard"),
    path("dashboard/buyer/", views.buyer_dashboard, name="buyer_dashboard"),
    # Auth
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="core/login.html"),
        name="login",
    ),
    path("logout/", auth_views.LogoutView.as_view(next_page="home"), name="logout"),
    path("signup/", views.signup, name="signup"),
]
