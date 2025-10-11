from django.contrib import admin
from .models import Address, PromoCode, Order, OrderItem, OrderItemOption, OrderPromo

class OrderItemOptionInline(admin.TabularInline):
    model = OrderItemOption
    extra = 0

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'restaurant', 'status', 'total', 'created_at')
    list_filter = ('status', 'restaurant', 'created_at')
    date_hierarchy = 'created_at'
    inlines = [OrderItemInline]

admin.site.register(Address)
admin.site.register(PromoCode)
admin.site.register(OrderPromo)
