# core_app/management/commands/create_branches.py

import random
from django.core.management.base import BaseCommand
from core_app.models import Branch

class Command(BaseCommand):
    help = 'Create random branches without managers.'

    def add_arguments(self, parser):
        parser.add_argument('total', type=int, help='Indicates the number of branches to be created')

    def handle(self, *args, **kwargs):
        total = kwargs['total']

        branch_names = ['Downtown', 'Uptown', 'Riverside', 'Central', 'Parkview', 'Hilltop', 'West End', 'Eastside', 'Northpoint', 'Southview']
        locations = ['123 Main St', '456 Oak Ave', '789 Pine St', '101 Maple Dr', '202 Cedar Rd', '303 Birch Blvd', '404 Elm St', '505 Willow Ln']
        phone_prefix = '+44'  # Example UK phone number prefix

        for i in range(total):
            name = random.choice(branch_names) + f" Branch {i+1}"
            location = random.choice(locations) + f" Suite {random.randint(100, 999)}"
            phone = phone_prefix + str(random.randint(1000000000, 9999999999))

            Branch.objects.create(
                name=name,
                location=location,
                phone=phone
            )

            self.stdout.write(self.style.SUCCESS(f'Branch "{name}" created successfully!'))

        self.stdout.write(self.style.SUCCESS(f'Successfully created {total} branches.'))
