from django.db import models
from django.conf import settings
from catalog.models import Product

User = settings.AUTH_USER_MODEL

class Order(models.Model):
    STATUS_CHOICES =[
        ('pending', 'Waiting for delivery'),
        ('paid', 'paid'),
        ('shipped', 'in the way '),
        ('delivered', 'delivered'),
        ('canceled', 'canceled'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    total_price = models.DecimalField(max_digits=10, decimal_places=2 , default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'order {self.id} - {self.user.username}'

    def calculate_total(self):
        total = sum(item.total for item in self.items.all())
        self.total_price = total
        self.save()





class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.product.name} - {self.quantity}"

    @property
    def total_price(self):
        return self.price * self.quantity



