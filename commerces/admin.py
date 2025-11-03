from django.contrib import admin
from .models import (
    Address,
    Order,
    OrderItem,
    OrderItemOption,
    PromoCode,
    OrderPromo
)


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'created_at', 'is_deleted')
    list_filter = ('is_deleted',)
    search_fields = ('user__username',)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'restaurant', 'status', 'created_at', 'is_deleted')
    list_filter = ('status', 'is_deleted',)
    search_fields = ('user__username', 'restaurant__name')


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'created_at',)
    list_filter = ('order',)
    search_fields = ('order__id',)


@admin.register(OrderItemOption)
class OrderItemOptionAdmin(admin.ModelAdmin):
    list_display = ('id', 'order_item', 'created_at',)
    list_filter = ('order_item',)


@admin.register(PromoCode)
class PromoCodeAdmin(admin.ModelAdmin):
    list_display = ('id', 'code', 'created_at', 'is_deleted')
    search_fields = ('code',)
    list_filter = ('is_deleted',)


@admin.register(OrderPromo)
class OrderPromoAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'promo', 'created_at')
    list_filter = ('promo',)