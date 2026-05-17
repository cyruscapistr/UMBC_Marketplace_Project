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

from django.db import models
from django.contrib.auth.models import User
from marketplace_additem.models import Item


class BuyRequest(models.Model):

    UMBC_PLACES = [
        ("LIB", "Library"),
        ("SU", "Student Union"),
        ("ENG", "Engineering Building"),
        ("COM", "Commons"),
        ("ITE", "ITE Building"),
    ]


    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("ACCEPTED", "Accepted"),
        ("REJECTED", "Rejected"),
        ("COMPLETED", "Completed"),
        ("CANCELLED", "Cancelled"),
    ]


    buyer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="buy_requests")
    seller = models.ForeignKey(User, on_delete=models.CASCADE, related_name="sell_requests")

    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name="buy_requests")
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="PENDING")

    message = models.TextField(blank=True)

    meeting_date = models.DateField(null=True, blank=True)

    meeting_time = models.TimeField(null=True, blank=True)

    request_date = models.DateTimeField(auto_now_add=True)

    # THIS IS AN OPTIONAL FIELD FOR PLACE IN UMBC TO MEET-UP (FOREIGNKEY)
    place = models.CharField(max_length=25, choices=UMBC_PLACES, null=True, blank=True)

    def __str__(self):
        return f"{self.buyer} → {self.item} ({self.status})"
