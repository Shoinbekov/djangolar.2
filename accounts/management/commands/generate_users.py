from django.core.management.base import BaseCommand
from django.utils import timezone
from accounts.models import CustomUser
from faker import Faker
import random
from datetime import date
from django.db import transaction

fake = Faker()

class Command(BaseCommand):
    help = "Generate 10,000 fake users"

    def handle(self, *args, **options):
        roles = ["admin", "manager", "employee"]
        departments = ["IT", "HR", "Sales", "Finance"]
        users = []

        for _ in range(10000):
            birth = fake.date_between(start_date=date(1975, 1, 1), end_date=date(2005, 12, 31))
            users.append(CustomUser(
                email=fake.unique.email(),
                username=fake.user_name(),
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                phone=fake.phone_number(),
                city=fake.city(),
                country=fake.country(),
                department=random.choice(departments),
                role=random.choice(roles),
                birth_date=birth,
                salary=random.randint(100000, 1000000),
                is_active=True,
                is_staff=random.choice([True, False]),
                date_joined=fake.date_time_this_decade(),
            ))

            if len(users) >= 1000:
                CustomUser.objects.bulk_create(users)
                users.clear()

        if users:
            CustomUser.objects.bulk_create(users)

        self.stdout.write(self.style.SUCCESS("10,000 users created successfully!"))