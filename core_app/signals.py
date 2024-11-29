from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from core_app.models import Branch, Service
from django.utils.text import slugify


@receiver(post_save, sender=Branch)
def create_branch_slug(sender, instance, created, **kwargs):
    """ Create a slug for a new Branch """
    if created:
        instance.slug = slugify(instance.name)
        instance.save()


@receiver(post_save, sender=Service)
def create_service_slug(sender, instance, created, **kwargs):
    """ Create a slug for a new Service """
    if created:
        instance.slug = slugify(instance.name)
        instance.save()


@receiver(post_delete, sender=Branch)
def delete_branch_image(sender, instance, **kwargs):
    """ Delete image file when a Branch is deleted """
    if instance.image:
        instance.image.delete()