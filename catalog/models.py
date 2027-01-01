from django.db import models


class Shop(models.Model):
    name = models.CharField(max_length=100, unique=True)
    website = models.URLField(unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=255, db_index=True)
    brand = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    specifications = models.JSONField(default=dict, blank=True)
    categories = models.ManyToManyField(Category, related_name="products", blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Offer(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="offers"
    )
    shop = models.ForeignKey(Shop, on_delete=models.CASCADE, related_name="offers")
    url = models.URLField(max_length=500, unique=True)
    image_url = models.URLField(max_length=1000, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_available = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["price"]

    def __str__(self):
        return f"{self.product} - {self.shop}: {self.price} PLN"
