
from django.db import models
from inventory.models import Product


class Sale(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name='sales'
    )

    quantity = models.PositiveIntegerField()

    unit_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    total_price = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    sale_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.name} - {self.quantity} units"
