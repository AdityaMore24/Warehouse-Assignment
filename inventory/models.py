from django.db import models

class ProductMaster(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    sku = models.CharField(max_length=100, unique=True)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

class StockTransaction(models.Model):
    TRANSACTION_TYPES = [('IN', 'IN'), ('OUT', 'OUT')]
    transaction_type = models.CharField(max_length=3, choices=TRANSACTION_TYPES)
    transaction_date = models.DateField()
    reference_note = models.CharField(max_length=255, blank=True)

class StockTransactionDetail(models.Model):
    transaction = models.ForeignKey(StockTransaction, on_delete=models.CASCADE)
    product = models.ForeignKey(ProductMaster, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
