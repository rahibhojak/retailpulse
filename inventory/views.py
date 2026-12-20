
import csv
from decimal import Decimal

from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import F, Q
from django.http import HttpResponse
from django.shortcuts import render

from .models import Product


def is_manager(user):
    return user.is_superuser or user.groups.filter(name="Manager").exists()


@login_required
def dashboard(request):
    products = Product.objects.all().order_by('name')

    # Search by product name or SKU
    search_query = request.GET.get('search', '').strip()

    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(sku__icontains=search_query)
        )

    # Filter by category
    selected_category = request.GET.get('category', '')

    if selected_category:
        products = products.filter(category=selected_category)

    # Filter by stock status
    stock_status = request.GET.get('status', '')

    if stock_status == 'low':
        products = products.filter(
            quantity__gt=0,
            quantity__lte=F('reorder_level')
        )

    elif stock_status == 'out':
        products = products.filter(quantity=0)

    elif stock_status == 'in':
        products = products.filter(
            quantity__gt=F('reorder_level')
        )

    # Dashboard statistics (always use all products)
    all_products = Product.objects.all()

    total_products = all_products.count()

    total_units = sum(
        p.quantity for p in all_products
    )

    low_stock_count = all_products.filter(
        quantity__lte=F('reorder_level')
    ).count()

    inventory_value = sum(
        (p.price * p.quantity for p in all_products),
        Decimal('0.00')
    )

    categories = (
        Product.objects.order_by()
        .values_list('category', flat=True)
        .distinct()
    )

    context = {
        'products': products,
        'total_products': total_products,
        'total_units': total_units,
        'low_stock_count': low_stock_count,
        'inventory_value': inventory_value,
        'categories': categories,
        'search_query': search_query,
        'selected_category': selected_category,
        'stock_status': stock_status,
        'is_manager': is_manager(request.user),
    }

    return render(
        request,
        'inventory/dashboard.html',
        context
    )


@login_required
def stock_alerts(request):
    low_stock_products = Product.objects.filter(
        quantity__gt=0,
        quantity__lte=F('reorder_level')
    )

    out_of_stock_products = Product.objects.filter(
        quantity=0
    )

    context = {
        'low_stock_products': low_stock_products,
        'out_of_stock_products': out_of_stock_products,
        'is_manager': is_manager(request.user),
    }

    return render(
        request,
        'inventory/stock_alerts.html',
        context
    )


@login_required
@user_passes_test(is_manager)
def export_inventory(request):
    products = Product.objects.all().order_by('name')

    response = HttpResponse(
        content_type='text/csv; charset=utf-8'
    )

    response['Content-Disposition'] = (
        'attachment; filename="retailpulse_inventory.csv"'
    )

    # Excel-friendly UTF-8 encoding
    response.write('\ufeff')

    writer = csv.writer(response)

    writer.writerow([
        'Product Name',
        'SKU',
        'Category',
        'Price',
        'Quantity',
        'Reorder Level',
        'Stock Value',
        'Stock Status'
    ])

    for product in products:
        if product.quantity == 0:
            status = 'Out of Stock'
        elif product.quantity <= product.reorder_level:
            status = 'Low Stock'
        else:
            status = 'In Stock'

        writer.writerow([
            product.name,
            product.sku,
            product.category,
            product.price,
            product.quantity,
            product.reorder_level,
            product.price * product.quantity,
            status
        ])

    return response
