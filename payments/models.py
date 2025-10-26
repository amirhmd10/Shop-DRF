from django.db import models
from django.conf import settings
from orders.models import Order
import uuid

User = settings.AUTH_USER_MODEL

class Payment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'pending'),
        ('success', 'success'),
        ('failed', 'failed'),
        ('canceled', 'canceled'),
    ]
    order = models.OneToOneField(Order, on_delete=models.CASCADE , related_name='payment')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='payment')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    authority = models.CharField(max_length=255, blank=True , null=True)
    ref_id = models.CharField(max_length=255, blank=True , null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment for Order #{self.order.id} - {self.status}"

