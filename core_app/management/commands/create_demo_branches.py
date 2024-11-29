import random
from django.core.management.base import BaseCommand
from core_app.models import Branch

class Command(BaseCommand):
    help = "Create 10 demo branches with mixed active and inactive statuses."

    def handle(self, *args, **kwargs):
        demo_branches = [
            {"name": "Downtown Branch", "location": "123 Main St, Downtown", "phone": "123-456-7890", "email": "downtown@example.com"},
            {"name": "Uptown Branch", "location": "456 Elm St, Uptown", "phone": "987-654-3210", "email": "uptown@example.com"},
            {"name": "Midtown Branch", "location": "789 Oak St, Midtown", "phone": "456-123-7890", "email": "midtown@example.com"},
            {"name": "Eastside Branch", "location": "321 Maple Ave, Eastside", "phone": "321-654-9870", "email": "eastside@example.com"},
            {"name": "Westside Branch", "location": "654 Pine St, Westside", "phone": "789-456-1230", "email": "westside@example.com"},
            {"name": "North Branch", "location": "159 Birch Rd, Northside", "phone": "159-753-4862", "email": "north@example.com"},
            {"name": "South Branch", "location": "753 Cedar Ln, Southside", "phone": "753-951-2486", "email": "south@example.com"},
            {"name": "Central Branch", "location": "951 Walnut Blvd, Central", "phone": "951-357-4862", "email": "central@example.com"},
            {"name": "Hilltop Branch", "location": "852 Chestnut Hill, Hilltop", "phone": "852-963-7418", "email": "hilltop@example.com"},
            {"name": "Seaside Branch", "location": "369 Ocean Dr, Seaside", "phone": "369-852-1470", "email": "seaside@example.com"},
        ]

        created_count = 0

        for branch_data in demo_branches:
            is_active = random.choice([True, False])  # Randomly set active status
            branch, created = Branch.objects.get_or_create(
                name=branch_data['name'],
                defaults={
                    "location": branch_data['location'],
                    "phone": branch_data['phone'],
                    "email": branch_data['email'],
                    "is_active": is_active,
                }
            )
            if created:
                status = "Active" if is_active else "Inactive"
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f"Created branch: {branch.name} ({status})"))
            else:
                self.stdout.write(self.style.WARNING(f"Branch already exists: {branch.name}"))

        self.stdout.write(self.style.SUCCESS(f"Demo branches setup completed. Total created: {created_count}"))
