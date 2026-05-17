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
from django.contrib.auth.models import User
from django.dispatch import receiver
from .models import Profile

@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_profile(sender, instance, **kwargs):
    instance.profile.save()