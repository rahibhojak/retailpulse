
from django.contrib import admin
from .models import Sale


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):

    list_display = (
        'product',
        'quantity',
        'unit_price',
        'total_price',
        'sale_date',
    )

    list_filter = ('sale_date',)
    search_fields = ('product__name',)
