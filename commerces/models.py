from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib.auth.models import User
from abstracts.models import AbstractSoftDeletableModel
from catalogs.models import Restaurant

class Address(AbstractSoftDeletableModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='addresses')
    city = models.CharField(max_length=100)
    street = models.CharField(max_length=100)
    house_number = models.CharField(max_length=20)
    def __str__(self): return f'{self.city}, {self.street} {self.house_number}'

class PromoCode(AbstractSoftDeletableModel):
    code = models.CharField(max_length=50, unique=True)  # уникальность по заданию
    discount_percent = models.DecimalField(max_digits=5, decimal_places=2,
                                           validators=[MinValueValidator(0), MaxValueValidator(100)])
    def __str__(self): return self.code

class Order(AbstractSoftDeletableModel):
    STATUS_CHOICES = [
        ('new', 'New'),
        ('confirmed', 'Confirmed'),
        ('delivering', 'Delivering'),
        ('done', 'Done'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='orders')
    address = models.ForeignKey(Address, on_delete=models.PROTECT, related_name='orders')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')

    subtotal = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)], default=0)
    discount_total = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)], default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)], default=0)

    promo_codes = models.ManyToManyField(PromoCode, through='OrderPromo', related_name='orders')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self): return f'Order #{self.id} [{self.status}]'

class OrderItem(AbstractSoftDeletableModel):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    # snapshot:
    item_name = models.CharField(max_length=100)
    item_price = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(0)])
    quantity = models.PositiveIntegerField(default=1)
    line_total = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])

    def __str__(self): return f'{self.item_name} x{self.quantity}'

class OrderItemOption(AbstractSoftDeletableModel):
    order_item = models.ForeignKey(OrderItem, on_delete=models.CASCADE, related_name='options')
    option_name = models.CharField(max_length=100)
    price_delta = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(0)])
    def __str__(self): return self.option_name

class OrderPromo(AbstractSoftDeletableModel):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    promo = models.ForeignKey(PromoCode, on_delete=models.CASCADE)
    applied_amount = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(0)])

    class Meta:
        unique_together = ('order', 'promo')

    def __str__(self): return f'{self.order} + {self.promo} ({self.applied_amount})'
