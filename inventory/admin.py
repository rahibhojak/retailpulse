
from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'sku',
        'category',
        'price',
        'quantity'
    )

    search_fields = (
        'name',
        'sku',
        'category'
    )

    list_filter = ('category',)

    # Only users with add permission can create products
    def has_add_permission(self, request):
        return (
            request.user.is_superuser
            or request.user.groups.filter(name="Manager").exists()
        )

    # Only Managers and superusers can edit products
    def has_change_permission(self, request, obj=None):
        return (
            request.user.is_superuser
            or request.user.groups.filter(name="Manager").exists()
        )

    # Only Managers and superusers can delete products
    def has_delete_permission(self, request, obj=None):
        return (
            request.user.is_superuser
            or request.user.groups.filter(name="Manager").exists()
        )

    # Managers and Staff can view products in Django Admin
    def has_view_permission(self, request, obj=None):
        return (
            request.user.is_superuser
            or request.user.groups.filter(
                name__in=["Manager", "Staff"]
            ).exists()
        )
