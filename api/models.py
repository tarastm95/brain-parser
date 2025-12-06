from django.db import models

class Product(models.Model):
    url = models.URLField(max_length=500, unique=False)
    full_name = models.CharField(max_length=512,null=True, blank=True)
    color = models.CharField(max_length=128, null=True, blank=True)
    memory = models.CharField(max_length=128, null=True, blank=True)
    manufacturer = models.CharField(max_length=128, null=True, blank=True)
    price_regular = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    price_discount = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    photos = models.JSONField(null=True, blank=True)
    product_code = models.CharField(max_length=128, null=True, blank=True)
    review_count = models.IntegerField(null=True, blank=True)
    diagonal = models.CharField(max_length=128, null=True, blank=True)
    resolution = models.CharField(max_length=128, null=True, blank=True)
    characteristics = models.JSONField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

