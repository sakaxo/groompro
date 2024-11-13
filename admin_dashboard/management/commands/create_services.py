from django.core.management.base import BaseCommand
from core_app.models import Service

class Command(BaseCommand):
    help = "Create 20 sample salon/barbershop services"

    def handle(self, *args, **kwargs):
        # Predefined list of salon/barbershop services with durations and prices
        services_data = [
            {"name": "Haircut", "description": "Standard men's or women's haircut", "duration": 30, "base_price": 20.00},
            {"name": "Beard Trim", "description": "Trim and shape your beard", "duration": 15, "base_price": 10.00},
            {"name": "Shampoo and Blow Dry", "description": "Wash and blow dry your hair", "duration": 40, "base_price": 25.00},
            {"name": "Facial", "description": "Deep cleansing facial treatment", "duration": 60, "base_price": 50.00},
            {"name": "Manicure", "description": "Basic manicure with nail polish", "duration": 30, "base_price": 15.00},
            {"name": "Pedicure", "description": "Pedicure with foot soak and nail care", "duration": 45, "base_price": 25.00},
            {"name": "Hair Coloring", "description": "Full hair coloring treatment", "duration": 90, "base_price": 60.00},
            {"name": "Highlights", "description": "Add highlights to your hair", "duration": 75, "base_price": 50.00},
            {"name": "Waxing", "description": "Full body waxing", "duration": 60, "base_price": 40.00},
            {"name": "Eyebrow Shaping", "description": "Shape and groom your eyebrows", "duration": 15, "base_price": 12.00},
            {"name": "Hair Styling", "description": "Style your hair for a special occasion", "duration": 45, "base_price": 30.00},
            {"name": "Perm", "description": "Get your hair curled with a perm treatment", "duration": 120, "base_price": 80.00},
            {"name": "Massage", "description": "Relaxing massage to relieve stress", "duration": 60, "base_price": 45.00},
            {"name": "Keratin Treatment", "description": "Smoothing treatment for frizzy hair", "duration": 90, "base_price": 100.00},
            {"name": "Hair Removal", "description": "Laser or electrolysis hair removal", "duration": 45, "base_price": 60.00},
            {"name": "Scalp Treatment", "description": "Deep cleansing and revitalizing scalp treatment", "duration": 30, "base_price": 35.00},
            {"name": "Bridal Hair & Makeup", "description": "Professional bridal hair and makeup service", "duration": 120, "base_price": 150.00},
            {"name": "Hot Towel Shave", "description": "Traditional straight razor shave with hot towel", "duration": 30, "base_price": 25.00},
            {"name": "Hair Extensions", "description": "Add length and volume to your hair", "duration": 120, "base_price": 150.00},
            {"name": "Kids Haircut", "description": "Haircut for children", "duration": 20, "base_price": 15.00},
        ]

        created_services = []
        for data in services_data:
            service, created = Service.objects.get_or_create(**data)
            if created:
                created_services.append(service)
                self.stdout.write(self.style.SUCCESS(f"Created {service}"))

        self.stdout.write(self.style.SUCCESS(f"{len(created_services)} Services created successfully!"))
