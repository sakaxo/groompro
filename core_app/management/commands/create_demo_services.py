import random
from django.core.management.base import BaseCommand
from core_app.models import Service

class Command(BaseCommand):
    help = "Create 20 demo services with mixed active and inactive statuses."

    def handle(self, *args, **kwargs):
        demo_services = [
            {"name": "Basic Haircut", "description": "A simple and clean haircut.", "duration": 30, "base_price": 15.00},
            {"name": "Deluxe Haircut", "description": "A stylish haircut with extras.", "duration": 45, "base_price": 25.00},
            {"name": "Beard Trim", "description": "Neat and clean beard trimming.", "duration": 20, "base_price": 10.00},
            {"name": "Shave", "description": "A clean and smooth shave.", "duration": 15, "base_price": 8.00},
            {"name": "Hair Coloring", "description": "Full or partial hair coloring.", "duration": 60, "base_price": 50.00},
            {"name": "Facial Treatment", "description": "A relaxing facial treatment.", "duration": 40, "base_price": 30.00},
            {"name": "Hair Wash", "description": "A refreshing hair wash.", "duration": 10, "base_price": 5.00},
            {"name": "Scalp Massage", "description": "A soothing scalp massage.", "duration": 20, "base_price": 12.00},
            {"name": "Hair Styling", "description": "Professional hair styling.", "duration": 30, "base_price": 20.00},
            {"name": "Hair Straightening", "description": "Temporary hair straightening.", "duration": 50, "base_price": 35.00},
            {"name": "Perming", "description": "Professional perming service.", "duration": 90, "base_price": 70.00},
            {"name": "Eyebrow Shaping", "description": "Perfectly shaped eyebrows.", "duration": 10, "base_price": 8.00},
            {"name": "Manicure", "description": "A relaxing manicure session.", "duration": 30, "base_price": 25.00},
            {"name": "Pedicure", "description": "A refreshing pedicure session.", "duration": 40, "base_price": 30.00},
            {"name": "Head Massage", "description": "Relieve stress with a head massage.", "duration": 20, "base_price": 15.00},
            {"name": "Hot Towel Treatment", "description": "A luxurious hot towel experience.", "duration": 10, "base_price": 10.00},
            {"name": "Hair Extensions", "description": "Professional hair extension service.", "duration": 120, "base_price": 150.00},
            {"name": "Kids Haircut", "description": "A fun and neat haircut for kids.", "duration": 20, "base_price": 10.00},
            {"name": "Hair Treatment", "description": "Advanced hair treatment for shine and strength.", "duration": 50, "base_price": 60.00},
            {"name": "Wedding Package", "description": "A complete hair and beauty package for weddings.", "duration": 180, "base_price": 200.00},
        ]

        created_count = 0

        for service_data in demo_services:
            is_active = random.choice([True, False])  # Randomly set active status
            service, created = Service.objects.get_or_create(
                name=service_data['name'],
                defaults={
                    "description": service_data['description'],
                    "duration": service_data['duration'],
                    "base_price": service_data['base_price'],
                    "is_active": is_active,
                }
            )
            if created:
                status = "Active" if is_active else "Inactive"
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f"Created service: {service.name} ({status})"))
            else:
                self.stdout.write(self.style.WARNING(f"Service already exists: {service.name}"))

        self.stdout.write(self.style.SUCCESS(f"Demo services setup completed. Total created: {created_count}"))
