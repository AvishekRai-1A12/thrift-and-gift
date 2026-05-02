from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from .models import Product, Category, Order, Profile
from .forms import SignUpForm, ProductForm, DonationForm, OrderForm
from django.db.models import Q


def home(request):
    recent_products = Product.objects.filter(is_sold=False, is_donation=False).order_by(
        "-created_at"
    )[:4]
    recent_donations = Product.objects.filter(is_sold=False, is_donation=True).order_by(
        "-created_at"
    )[:4]
    return render(
        request,
        "core/home.html",
        {"recent_products": recent_products, "recent_donations": recent_donations},
    )


def shop(request):
    query = request.GET.get("q", "")
    category_slug = request.GET.get("category", "")
    products = Product.objects.filter(is_sold=False, is_donation=False)

    if query:
        products = products.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )

    if category_slug:
        products = products.filter(category__slug=category_slug)

    categories = Category.objects.all()
    return render(
        request,
        "core/shop.html",
        {
            "products": products,
            "categories": categories,
            "query": query,
            "selected_category": category_slug,
        },
    )


def donations(request):
    donations = Product.objects.filter(is_sold=False, is_donation=True)
    return render(request, "core/donations.html", {"donations": donations})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "core/product_detail.html", {"product": product})


@login_required
def sell_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.seller = request.user
            product.save()
            return redirect("seller_dashboard")
    else:
        form = ProductForm()
    return render(request, "core/sell_product.html", {"form": form})


@login_required
def donate_product(request):
    if request.method == "POST":
        form = DonationForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.seller = request.user
            product.save()
            return redirect("seller_dashboard")
    else:
        form = DonationForm()
    return render(request, "core/donate_product.html", {"form": form})


@login_required
def place_order(request, pk):
    product = get_object_or_404(Product, pk=pk, is_sold=False)

    # Prevent seller from buying their own product
    if product.seller == request.user:
        return redirect("product_detail", pk=pk)

    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.product = product
            order.buyer = request.user
            order.save()

            # Update product quantity or status
            product.quantity -= order.quantity
            if product.quantity <= 0:
                product.is_sold = True
            product.save()

            return redirect("buyer_dashboard")
    else:
        # Pre-fill with user's profile info
        initial_data = {
            "full_name": request.user.get_full_name(),
            "phone": request.user.profile.phone,
            "address": request.user.profile.address,
        }
        form = OrderForm(initial=initial_data)
    return render(request, "core/place_order.html", {"form": form, "product": product})


@login_required
def seller_dashboard(request):
    my_products = Product.objects.filter(seller=request.user).order_by("-created_at")
    # Orders for items I am selling
    incoming_orders = Order.objects.filter(product__seller=request.user).order_by(
        "-created_at"
    )
    return render(
        request,
        "core/seller_dashboard.html",
        {"my_products": my_products, "incoming_orders": incoming_orders},
    )


@login_required
def buyer_dashboard(request):
    my_orders = Order.objects.filter(buyer=request.user).order_by("-created_at")
    return render(request, "core/buyer_dashboard.html", {"my_orders": my_orders})


def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = SignUpForm()
    return render(request, "core/signup.html", {"form": form})
