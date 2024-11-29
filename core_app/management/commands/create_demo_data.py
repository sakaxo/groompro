from django.core.management import call_command
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create demo data for testing and presentation purposes."

    def handle(self, *args, **kwargs):
        # List of commands to run
        commands = [
            "create_demo_branches",
            "create_demo_services", 
        ]

        self.stdout.write(self.style.SUCCESS("\n Starting demo data creation...... \n"))

        for command in commands:
            self.stdout.write(self.style.NOTICE(f"Running: {command}"))
            try:
                call_command(command)
                self.stdout.write(self.style.SUCCESS(f"Completed: {command} \n"))

            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Failed: {command}"))
                self.stdout.write(self.style.ERROR(str(e)))

        self.stdout.write(self.style.SUCCESS("Demo data creation completed."))
