from django.core.management import call_command
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Initialize the system by running all setup and default configuration tasks."

    def handle(self, *args, **kwargs):
        # List of commands to run
        commands = [
            "setup_global_jobtypes", 
        ]

        self.stdout.write(self.style.SUCCESS("\n Starting system initialization... \n"))

        for command in commands:
            self.stdout.write(self.style.NOTICE(f"Running: {command}"))
            try:
                call_command(command)
                self.stdout.write(self.style.SUCCESS(f"Completed: {command} \n"))

            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Failed: {command}"))
                self.stdout.write(self.style.ERROR(str(e)))

        self.stdout.write(self.style.SUCCESS("System initialization completed successfully."))
