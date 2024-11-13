from django.core.management.base import BaseCommand
from core_app.models import Branch

class Command(BaseCommand):
    help = "Create 10 sample Branch instances"

    def handle(self, *args, **kwargs):
        branches_data = [
           {"name": "Downtown Salon", "location": "123 Main St, Downtown, City", "phone": "123-456-7890"},
            {"name": "City Center Barber", "location": "456 Elm St, City Center, City", "phone": "234-567-8901"},
            {"name": "Westside Unisex Salon", "location": "789 Oak St, Westside, City", "phone": "345-678-9012"},
            {"name": "East End Barbershop", "location": "101 Pine St, East End, City", "phone": "456-789-0123"},
            {"name": "North Branch Salon", "location": "202 Maple Ave, North City", "phone": "567-890-1234"},
            {"name": "Southside Grooming", "location": "303 Birch Rd, Southside, City", "phone": "678-901-2345"},
            {"name": "Central Barber Shop", "location": "404 Cedar Blvd, Central City", "phone": "789-012-3456"},
            {"name": "Lakeside Salon", "location": "505 Lakeview Dr, Lakeside, City", "phone": "890-123-4567"},
            {"name": "Mountain Peak Barber", "location": "606 Peak Rd, Mountain View, City", "phone": "901-234-5678"},
            {"name": "Riverfront Beauty Salon", "location": "707 River Rd, Riverfront, City", "phone": "012-345-6789"},
        ]

        created_branches = []
        for data in branches_data:
            branch, created = Branch.objects.get_or_create(**data)
            if created:
                created_branches.append(branch)
                self.stdout.write(self.style.SUCCESS(f"Created {branch}"))

        self.stdout.write(self.style.SUCCESS(f"{len(created_branches)} Branches created successfully!"))