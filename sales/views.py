
import csv
from decimal import Decimal

from django.contrib.auth.decorators import login_required, user_passes_test
from django.db import transaction
from django.db.models import Sum, Count
from django.db.models.functions import TruncDate
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.utils.dateparse import parse_date

from inventory.models import Product
from .models import Sale


# --------------------------------------------------
# ROLE CHECK
# --------------------------------------------------

def is_manager(user):
    return user.is_superuser or user.groups.filter(
        name="Manager"
    ).exists()


# --------------------------------------------------
# 1. RECORD A NEW SALE
# --------------------------------------------------

@login_required
def new_sale(request):
    error = None

    if request.method == 'POST':
        product_id = request.POST.get('product')
        quantity_input = request.POST.get('quantity')

        try:
            quantity = int(quantity_input)

            if quantity <= 0:
                raise ValueError

            with transaction.atomic():

                product = Product.objects.select_for_update().get(
                    id=product_id
                )

                if product.quantity < quantity:
                    error = (
                        f"Only {product.quantity} units of "
                        f"{product.name} are available."
                    )

                else:
                    unit_price = product.price
                    total_price = unit_price * quantity

                    Sale.objects.create(
                        product=product,
                        quantity=quantity,
                        unit_price=unit_price,
                        total_price=total_price
                    )

                    product.quantity -= quantity
                    product.save(update_fields=['quantity'])

            if not error:
                return redirect('sale_history')

        except Product.DoesNotExist:
            error = "Please select a valid product."

        except (ValueError, TypeError):
            error = "Please enter a valid positive quantity."

    products = Product.objects.filter(
        quantity__gt=0
    ).order_by('name')

    context = {
        'products': products,
        'error': error,
        'is_manager': is_manager(request.user),
    }

    return render(request, 'sales/new_sale.html', context)


# --------------------------------------------------
# 2. SHARED SALES FILTERING
# --------------------------------------------------

def get_filtered_sales(request):

    sales = Sale.objects.select_related(
        'product'
    ).order_by('-sale_date')

    search_query = request.GET.get('search', '').strip()
    selected_product = request.GET.get('product', '')
    start_date = request.GET.get('start_date', '')
    end_date = request.GET.get('end_date', '')

    if search_query:
        sales = sales.filter(
            product__name__icontains=search_query
        )

    if selected_product:
        sales = sales.filter(
            product_id=selected_product
        )

    parsed_start_date = parse_date(start_date) if start_date else None

    if parsed_start_date:
        sales = sales.filter(
            sale_date__date__gte=parsed_start_date
        )

    parsed_end_date = parse_date(end_date) if end_date else None

    if parsed_end_date:
        sales = sales.filter(
            sale_date__date__lte=parsed_end_date
        )

    filters = {
        'search_query': search_query,
        'selected_product': selected_product,
        'start_date': start_date,
        'end_date': end_date,
    }

    return sales, filters


# --------------------------------------------------
# 3. SALES HISTORY
# --------------------------------------------------

@login_required
def sale_history(request):

    sales, filters = get_filtered_sales(request)

    total_transactions = sales.count()

    sales_summary = sales.aggregate(
        total_revenue=Sum('total_price'),
        total_units=Sum('quantity')
    )

    total_revenue = (
        sales_summary['total_revenue'] or Decimal('0.00')
    )

    total_units = sales_summary['total_units'] or 0

    products = Product.objects.all().order_by('name')

    context = {
        'sales': sales,
        'products': products,
        'total_transactions': total_transactions,
        'total_revenue': total_revenue,
        'total_units': total_units,
        'is_manager': is_manager(request.user),
        **filters,
    }

    return render(
        request,
        'sales/sale_history.html',
        context
    )


# --------------------------------------------------
# 4. ANALYTICS DASHBOARD - MANAGER ONLY
# --------------------------------------------------

@login_required
@user_passes_test(is_manager)
def analytics_dashboard(request):

    sales_summary = Sale.objects.aggregate(
        total_revenue=Sum('total_price'),
        total_units=Sum('quantity'),
        total_transactions=Count('id')
    )

    total_revenue = (
        sales_summary['total_revenue'] or Decimal('0.00')
    )

    total_units = sales_summary['total_units'] or 0

    total_transactions = sales_summary['total_transactions']

    best_products = list(
        Sale.objects.values('product__name')
        .annotate(
            units_sold=Sum('quantity'),
            revenue=Sum('total_price')
        )
        .order_by('-units_sold')
    )

    best_product = (
        best_products[0] if best_products else None
    )

    daily_sales = list(
        Sale.objects.annotate(
            day=TruncDate('sale_date')
        )
        .values('day')
        .annotate(
            revenue=Sum('total_price')
        )
        .order_by('day')
    )

    category_sales = list(
        Sale.objects.values('product__category')
        .annotate(
            revenue=Sum('total_price')
        )
        .order_by('-revenue')
    )

    context = {
        'total_revenue': total_revenue,
        'total_units': total_units,
        'total_transactions': total_transactions,
        'best_product': best_product,
        'best_products': best_products,
        'daily_sales': daily_sales,
        'category_sales': category_sales,
    }

    return render(
        request,
        'analytics/dashboard.html',
        context
    )


# --------------------------------------------------
# 5. EXPORT FILTERED SALES - MANAGER ONLY
# --------------------------------------------------

@login_required
@user_passes_test(is_manager)
def export_sales(request):

    sales, filters = get_filtered_sales(request)

    response = HttpResponse(
        content_type='text/csv; charset=utf-8'
    )

    response['Content-Disposition'] = (
        'attachment; filename="retailpulse_sales.csv"'
    )

    response.write('\ufeff')

    writer = csv.writer(response)

    writer.writerow([
        'Sale ID',
        'Product Name',
        'SKU',
        'Category',
        'Quantity',
        'Unit Price',
        'Total Price',
        'Sale Date'
    ])

    for sale in sales:

        writer.writerow([
            sale.id,
            sale.product.name,
            sale.product.sku,
            sale.product.category,
            sale.quantity,
            sale.unit_price,
            sale.total_price,
            sale.sale_date.strftime('%Y-%m-%d %H:%M:%S')
        ])

    return response
