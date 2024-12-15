from django.contrib.auth import get_user_model
from django.db import models
import uuid

User = get_user_model()

class BranchManager(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE, 
        related_name="branch_manager"
    )
    branches = models.ManyToManyField(
        'core_app.Branch',
        related_name='managers',
        blank=True,
        help_text="Branches the manager is responsible for."
    )
    bio = models.TextField(
        blank=True, 
        help_text="Short biography or description about the manager."
    )
    linkedin_handle = models.CharField(
        max_length=100, 
        blank=True, 
        help_text="LinkedIn profile handle."
    )

    def __str__(self):
        return f"Branch Manager: {self.user.get_full_name()}"

    def get_branches(self):
        """
        Returns a list of branches the manager is assigned to.
        """
        return self.branches.all()

    class Meta:
        verbose_name = "Branch Manager"
        verbose_name_plural = "Branch Managers"
        db_table = "branch_manager"
