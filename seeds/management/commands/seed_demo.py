from django.core.management.base import BaseCommand
from catalogs.models import Restaurant, Category, MenuItem
from commerces.models import Order, OrderItem, PromoCode, Address
from django.utils import timezone
from decimal import Decimal
import random


class Command(BaseCommand):
    help = "Seeds the database with demo data"

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING("Seeding demo data..."))

        # --- Категории ---
        categories = []
        for i in range(1, 6):
            cat, _ = Category.objects.get_or_create(name=f"Category {i}")
            categories.append(cat)

        # --- Рестораны ---
        restaurants = []
        for i in range(1, 6):
            rest, _ = Restaurant.objects.get_or_create(
                name=f"Restaurant {i}",
                address=f"Main Street {i}",
            )
            restaurants.append(rest)

        # --- Адреса (Address) ---
        addresses = []
        for i in range(1, 6):
            addr, _ = Address.objects.get_or_create(
                street=f"Street {i}",
                city="Dushanbe",
                house_number=str(i),
                user_id=1  # ⚠️ важно — временно ставим ID существующего юзера
            )
            addresses.append(addr)

        # --- Блюда ---
        items = []
        for i in range(1, 21):
            item, _ = MenuItem.objects.get_or_create(
                name=f"Menu Item {i}",
                restaurant=random.choice(restaurants),
                base_price=Decimal(random.randint(10, 50)),
                is_available=True,
            )
            items.append(item)

        # --- Промокоды ---
        for i in range(1, 6):
            PromoCode.objects.update_or_create(
                code=f"PROMO{i}",
                defaults={"discount_percent": random.randint(5, 20)}
            )

        # --- Заказы ---
        for i in range(1, 6):
            order, _ = Order.objects.get_or_create(
                created_at=timezone.now(),
                subtotal=random.randint(50, 200),
                total=random.randint(50, 200),
                status=random.choice(["new", "confirmed", "delivering", "done"]),
                restaurant=random.choice(restaurants),
                address=random.choice(addresses),
            )

            for item in random.sample(items, k=3):
                OrderItem.objects.get_or_create(
                    order=order,
                    item_name=item.name,
                    item_price=item.base_price,
                    quantity=random.randint(1, 3),
                    line_total=item.base_price * random.randint(1, 3),
                )

        self.stdout.write(self.style.SUCCESS("✅ Demo data created successfully!"))
