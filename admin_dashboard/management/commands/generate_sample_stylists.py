from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from core_app.models import Branch, Service
from barber_dashboard.models import StylistProfile
import random

User = get_user_model()

class Command(BaseCommand):
    help = 'Generate sample stylists with existing branches and services'

    def handle(self, *args, **kwargs):
        # Predefined stylist data
        stylist_data = [
            {
                "first_name": "John",
                "last_name": "Doe",
                "email": "john.doe@example.com",
                "phone_number": "1234567890",
                "experience_level": "master",
                "specialities": "Haircut, Beard Trim",
                "bio": "Experienced stylist specializing in haircuts and beard trims.",
                "hourly_rate": 30.0,
                "commission_rate": 15.0,
                "ratings": 4.8,
                "completed_appointments": 150,
                "status": "active",
                "priority": 1
            },
            {
                "first_name": "Jane",
                "last_name": "Smith",
                "email": "jane.smith@example.com",
                "phone_number": "9876543210",
                "experience_level": "senior",
                "specialities": "Hair Coloring, Styling",
                "bio": "Expert in hair coloring and styling with a flair for creativity.",
                "hourly_rate": 25.0,
                "commission_rate": 10.0,
                "ratings": 4.6,
                "completed_appointments": 120,
                "status": "active",
                "priority": 2
            },
        ]

        # Fetch existing branches
        branches = list(Branch.objects.all())
        if not branches:
            self.stdout.write(self.style.ERROR("No branches found in the system. Please create branches first."))
            return

        # Fetch existing services
        services = list(Service.objects.all())
        if not services:
            self.stdout.write(self.style.ERROR("No services found in the system. Please create services first."))
            return

        # Create Stylists
        self.stdout.write("Creating sample stylists...")
        for data in stylist_data:
            # Create user
            user = User.objects.create_user(
                email=data["email"],
                password="password123",
                first_name=data["first_name"],
                last_name=data["last_name"],
                phone_number=data["phone_number"],
                user_type="stylist"
            )

            # Randomly pick an existing branch
            branch = random.choice(branches)

            # Create stylist profile
            stylist = StylistProfile.objects.create(
                user=user,
                branch=branch,
                experience_level=data["experience_level"],
                specialities=data["specialities"],
                bio=data["bio"],
                hourly_rate=data["hourly_rate"],
                commission_rate=data["commission_rate"],
                ratings=data["ratings"],
                completed_appointments=data["completed_appointments"],
                status=data["status"],
                priority=data["priority"],
            )

            # Assign random services as specialties
            stylist.services.set(random.sample(services, min(len(services), 3)))  # Assign up to 3 services

        self.stdout.write(self.style.SUCCESS(f"Created {len(stylist_data)} stylists."))

        self.stdout.write(self.style.SUCCESS("Sample data creation complete!"))
