from django.core.management.base import BaseCommand
from core_app.models import (
    Branch, Service, BranchService,
)

class Command(BaseCommand):
    help = "Clear all demo data. Use with caution."

    def add_arguments(self, parser):
        # Add a --force option to bypass confirmation
        parser.add_argument('--force', action='store_true', help="Force deletion without confirmation.")

    def handle(self, *args, **kwargs):
        # Confirmation step
        if not kwargs['force']:
            confirm = input(
                "This will DELETE all data from the following tables:\n"
                "- Branch\n"
                "- Service\n"
                "- BranchService\n\n"
               
                "Type 'yes' to proceed: "
            )
            if confirm.lower() != 'yes':
                self.stdout.write(self.style.WARNING("Operation cancelled."))
                return

        # Models to delete
        models = [
            BranchService, Service, Branch,
        ]

        # Clear data for each model
        for model in models:
            deleted_count, _ = model.objects.all().delete()
            self.stdout.write(self.style.SUCCESS(f"Deleted {deleted_count} records from {model._meta.verbose_name_plural}."))

        self.stdout.write(self.style.SUCCESS("Demo data cleared successfully."))
