from django.db import models
from django.core.validators import MinValueValidator
from abstracts.models import AbstractSoftDeletableModel

class Cuisine(AbstractSoftDeletableModel):
    name = models.CharField(max_length=50, unique=True)
    def __str__(self): return self.name

class Restaurant(AbstractSoftDeletableModel):
    name = models.CharField(max_length=100)
    address = models.TextField(blank=True)
    cuisines = models.ManyToManyField(Cuisine, blank=True, related_name='restaurants')
    def __str__(self): return self.name

class Category(AbstractSoftDeletableModel):
    name = models.CharField(max_length=50, unique=True)
    def __str__(self): return self.name

class Option(AbstractSoftDeletableModel):
    name = models.CharField(max_length=50, unique=True)
    def __str__(self): return self.name

class MenuItem(AbstractSoftDeletableModel):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='menu_items')
    name = models.CharField(max_length=100)
    base_price = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(0)])
    is_available = models.BooleanField(default=True)

    # M2M через таблицы с доп. полями
    categories = models.ManyToManyField(Category, through='ItemCategory', related_name='items')
    options = models.ManyToManyField(Option, through='ItemOption', related_name='items')

    def __str__(self): return self.name

class ItemCategory(AbstractSoftDeletableModel):
    item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    position = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ('item', 'category')
        ordering = ['position']

    def __str__(self): return f'{self.item} → {self.category} ({self.position})'

class ItemOption(AbstractSoftDeletableModel):
    item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    option = models.ForeignKey(Option, on_delete=models.CASCADE)
    price_delta = models.DecimalField(max_digits=6, decimal_places=2, validators=[MinValueValidator(0)])
    is_default = models.BooleanField(default=False)

    class Meta:
        unique_together = ('item', 'option')

    def __str__(self): return f'{self.item} + {self.option} (Δ {self.price_delta})'

# По заданию упоминаются зоны доставки — простая модель
class DeliveryZone(AbstractSoftDeletableModel):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='delivery_zones')
    name = models.CharField(max_length=50)
    city = models.CharField(max_length=100, blank=True)
    fee = models.DecimalField(max_digits=6, decimal_places=2, validators=[MinValueValidator(0)], default=0)
    min_order = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(0)], default=0)

    class Meta:
        unique_together = ('restaurant', 'name')

    def __str__(self): return f'{self.restaurant} — {self.name}'
