from django.db.models.signals import post_save
from django.contrib.auth import get_user_model
from django.dispatch import receiver
from barber_dashboard.models import StylistProfile

User = get_user_model()



@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """
    Automatically creates a profile for specific user types upon user creation.
    """
    if created:
        pass # Do nothing if the user is not created
        # if instance.user_type == 'stylist':
        #     StylistProfile.objects.create(user=instance)

        # Future logic for other user types can go here, e.g.:
        # elif instance.user_type == 'customer':
        #     CustomerProfile.objects.create(user=instance)