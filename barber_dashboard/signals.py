from django.db.models.signals import post_delete
from django.dispatch import receiver
from .models import StylistProfile
from django.contrib.auth import get_user_model

User = get_user_model()


@receiver(post_delete, sender=StylistProfile)
def delete_related_user(sender, instance, **kwargs):
    try:
        if instance.user:
            instance.user.delete()
            
    except User.DoesNotExist:
        pass
