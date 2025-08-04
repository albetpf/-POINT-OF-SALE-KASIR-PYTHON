from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Staff(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100) # Contoh: Bar, Kitchen

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

class Order(models.Model):
    ORDER_TYPE_CHOICES = [
        ('Makan di tempat', 'Makan di Tempat'),
        ('Take Away', 'Take Away'),
    ]
    PAYMENT_CHOICES = [
        ('Cash', 'Cash'),
        ('Qris', 'QRIS'),
    ]

    staff = models.ForeignKey(Staff, on_delete=models.SET_NULL, null=True)
    order_type = models.CharField(max_length=20, choices=ORDER_TYPE_CHOICES)
    payment_method = models.CharField(max_length=10, choices=PAYMENT_CHOICES)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Order #{self.id} by {self.staff.name if self.staff else 'N/A'}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.quantity}x {self.product.name} for Order #{self.order.id}"