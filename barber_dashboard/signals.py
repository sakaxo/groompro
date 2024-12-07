from django.db.models.signals import post_delete
from django.dispatch import receiver
from .models import StylistProfile

@receiver(post_delete, sender=StylistProfile)
def delete_related_user(sender, instance, **kwargs):
    """
    Automatically deletes the related CustomUser when a StylistProfile is deleted.
    """
    if instance.user:
        instance.user.delete()
