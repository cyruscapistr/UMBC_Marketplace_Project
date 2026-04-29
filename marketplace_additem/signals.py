from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Item, ImageIndex


@receiver(post_save, sender=Item)
def create_index(sender, instance, created, **kwargs):
    if created:
        ImageIndex.objects.using("index_db").create(
            item_id=instance.id,
            image_path=instance.image.url if instance.image else "",
            search_text=f"{instance.title} {instance.description}"
        )