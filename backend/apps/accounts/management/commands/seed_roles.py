from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand
from django.db import transaction


class Command(BaseCommand):
    """
    Creates the default business user groups.
    """

    help = "Create the default business user roles."

    ROLE_NAMES = (
        "Administrator",
        "Inventory Manager",
        "Sales Staff",
    )

    @transaction.atomic
    def handle(self, *args, **options):
        created_roles = []
        existing_roles = []

        for role_name in self.ROLE_NAMES:

            group, created = Group.objects.get_or_create(
                name=role_name
            )

            if created:
                created_roles.append(role_name)
            else:
                existing_roles.append(role_name)

        for role in created_roles:
            self.stdout.write(
                self.style.SUCCESS(f"Created role: {role}")
            )

        for role in existing_roles:
            self.stdout.write(
                self.style.WARNING(f"Already exists: {role}")
            )

        self.stdout.write(
            self.style.SUCCESS("Role seeding completed.")
        )