#--------------------------------------------------------------------
#  UMBC MARKETPLACE PROJECT
#  Iris Melca Román Llanos
#  Cyrus Capistrano
#  Malek Hammad
#  Group #2 – Sapphire Group
#
#  Software Engineering, University of Maryland, Baltimore County
#  SENG 645 Advanced Software Engineering
#  Dr. Mohammad Samarah, Instructor
#  SPRING SEMESTER 2026
#----------------------------------------------------------------------

from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Item, ImageIndex


@receiver(post_save, sender=Item)
def create_or_update_index(sender, instance, created, **kwargs):

    search_text = f"{instance.title} {instance.description} {instance.category}"

    ImageIndex.objects.using("index_db").update_or_create(
        item_id=instance.id,
        defaults={
            "image_path": instance.image.url if instance.image else "",
            "search_text": search_text,
        }
    )
