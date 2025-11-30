from django.contrib import admin
from .models import (
    Restaurant,
    Cuisine,
    Category,
    Option,
    MenuItem,
    ItemCategory,
    ItemOption,
    DeliveryZone
)


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'created_at', 'is_deleted')
    search_fields = ('name',)
    list_filter = ('is_deleted',)


@admin.register(Cuisine)
class CuisineAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'created_at', 'is_deleted')
    search_fields = ('name',)
    list_filter = ('is_deleted',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'created_at', 'is_deleted')
    search_fields = ('name',)
    list_filter = ('is_deleted',)


@admin.register(Option)
class OptionAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'created_at', 'is_deleted')
    search_fields = ('name',)
    list_filter = ('is_deleted',)


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'restaurant', 'created_at', 'is_deleted')
    search_fields = ('name', 'restaurant__name')
    list_filter = ('is_deleted', 'restaurant')


@admin.register(ItemCategory)
class ItemCategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'category', 'created_at',)
    list_filter = ('category',)


@admin.register(ItemOption)
class ItemOptionAdmin(admin.ModelAdmin):
    list_display = ('id', 'option', 'created_at',)
    list_filter = ('option',)


@admin.register(DeliveryZone)
class DeliveryZoneAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'created_at', 'is_deleted')
    search_fields = ('name',)
    list_filter = ('is_deleted',)