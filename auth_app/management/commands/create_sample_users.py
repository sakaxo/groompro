from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
import random

User = get_user_model()

class Command(BaseCommand):
    help = 'Create 10 sample users for each role (Customer, Branch Manager, Barber, Secretary)'

    def handle(self, *args, **kwargs):
        roles = ['customer', 'branch_manager', 'barber', 'secretary']
        first_names = ['John', 'Jane', 'Michael', 'Emily', 'David', 'Sarah', 'Chris', 'Jessica', 'Daniel', 'Laura']
        last_names = ['Doe', 'Smith', 'Brown', 'Davis', 'Miller', 'Wilson', 'Taylor', 'Moore', 'Anderson', 'Thomas']

        for role in roles:
            for i in range(10):
                first_name = random.choice(first_names)
                last_name = random.choice(last_names)
                email = f"{first_name.lower()}.{last_name.lower()}.{i}@example.com"
                password = 'password123'

                if not User.objects.filter(email=email).exists():
                    user = User.objects.create_user(
                        first_name=first_name,
                        last_name=last_name,
                        email=email,
                        password=password,
                        role=role
                    )
                    user.save()
                    self.stdout.write(self.style.SUCCESS(f"Created {role}: {first_name} {last_name} ({email})"))

        self.stdout.write(self.style.SUCCESS("Sample users created successfully!"))
