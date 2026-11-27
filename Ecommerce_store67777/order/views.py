from decimal import Decimal

from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404

from main.models import Product
from .forms import OrderForm
from .models import OrderItem


def create_order(request):
    cart = request.session.get("cart", {})
    if not cart:
        return redirect("main")

    products = Product.objects.filter(id__in=cart.keys(), available=True)
    items = []
    total_price = Decimal("0.00")

    for product in products:
        quantity = int(cart.get(str(product.id), 0))
        if quantity <= 0:
            continue
        item_total = product.price * quantity
        items.append({
            "product": product,
            "quantity": quantity,
            "item_total": item_total,
        })
        total_price += item_total

    if not items:
        request.session["cart"] = {}
        return redirect("main")

    error = ""
    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                order = form.save()
                for item in items:
                    OrderItem.objects.create(
                        order=order,
                        product=item["product"],
                        price=item["product"].price,
                        quantity=item["quantity"],
                    )
            request.session["cart"] = {}
            return redirect("main")
        error = "Проверьте правильность заполнения данных."
    else:
        form = OrderForm()

    context = {
        "form": form,
        "error": error,
        "items": items,
        "total_price": total_price,
    }
    return render(request, "order/create_order.html", context)
