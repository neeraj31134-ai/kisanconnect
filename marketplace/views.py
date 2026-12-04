from decimal import Decimal
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q

from .models import Product, Category, Order


def product_list(request):
    products = Product.objects.filter(is_available=True).select_related("farmer", "category")

    query = request.GET.get("q", "").strip()
    category_slug = request.GET.get("category", "")
    sort = request.GET.get("sort", "newest")

    if query:
        products = products.filter(Q(name__icontains=query) | Q(location__icontains=query))
    if category_slug:
        products = products.filter(category__slug=category_slug)

    if sort == "price_low":
        products = products.order_by("price_per_unit")
    elif sort == "price_high":
        products = products.order_by("-price_per_unit")
    else:
        products = products.order_by("-created_at")

    paginator = Paginator(products, 9)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "page_obj": page_obj,
        "categories": Category.objects.all(),
        "query": query,
        "selected_category": category_slug,
        "sort": sort,
        "total_results": products.count(),
    }
    return render(request, "marketplace/product_list.html", context)


def product_detail(request, pk):
    product = get_object_or_404(Product.objects.select_related("farmer", "category"), pk=pk)
    related = Product.objects.filter(category=product.category, is_available=True).exclude(pk=pk)[:3]
    return render(request, "marketplace/product_detail.html", {"product": product, "related": related})


@login_required
def place_order(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.user.is_farmer:
        messages.error(request, "Farmer accounts list produce, they don't place orders. Switch to a buyer account to purchase.")
        return redirect("marketplace:product_detail", pk=pk)

    if request.method == "POST":
        quantity = Decimal(request.POST.get("quantity", "1"))
        address = request.POST.get("delivery_address", "")
        if quantity <= 0 or quantity > product.quantity_available:
            messages.error(request, "Please enter a valid quantity within the available stock.")
            return redirect("marketplace:product_detail", pk=pk)

        order = Order.objects.create(
            buyer=request.user,
            product=product,
            quantity=quantity,
            total_price=quantity * product.price_per_unit,
            delivery_address=address,
        )
        product.quantity_available -= quantity
        if product.quantity_available <= 0:
            product.is_available = False
        product.save()
        messages.success(request, f"Order placed! {product.farmer.get_full_name() or product.farmer.username} will confirm shortly.")
        return redirect("accounts:dashboard")

    return redirect("marketplace:product_detail", pk=pk)


@login_required
def add_product(request):
    if not request.user.is_farmer:
        messages.error(request, "Only farmer accounts can list produce.")
        return redirect("marketplace:product_list")

    categories = Category.objects.all()
    if request.method == "POST":
        Product.objects.create(
            farmer=request.user,
            category_id=request.POST.get("category") or None,
            name=request.POST.get("name"),
            description=request.POST.get("description"),
            price_per_unit=request.POST.get("price_per_unit"),
            unit=request.POST.get("unit"),
            quantity_available=request.POST.get("quantity_available"),
            harvest_date=request.POST.get("harvest_date"),
            location=request.POST.get("location"),
            is_organic=bool(request.POST.get("is_organic")),
            image=request.FILES.get("image"),
        )
        messages.success(request, "Your produce is now live on the marketplace.")
        return redirect("accounts:dashboard")

    return render(request, "marketplace/add_product.html", {"categories": categories})
