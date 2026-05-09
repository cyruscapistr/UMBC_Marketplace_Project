from django.db import models
from django.contrib.auth.models import User
from marketplace_additem.models import Item


# UMBC_PLACES TABLE FOR BUYER TO MEET 
class Place(models.Model):
    place_id = models.AutoField(primary_key=True)
    place_name = models.CharField(max_length=255)

    def __str__(self):
        return self.place_name
    

# MESSAGE TABLE
class Message(models.Model):

    UMBC_PLACES = [
        ("LIB", "Library"),
        ("SU", "Student Union"),
        ("ENG", "Engineering Building"),
        ("COM", "Commons"),
        ("ITE", "ITE Building"),
    ]

    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages')
    item = models.ForeignKey(Item, on_delete=models.CASCADE)

    message_content = models.TextField()
    message_date = models.DateTimeField(auto_now_add=True)
    
    is_read = models.BooleanField(default=False)

    # THIS IS AN OPTIONAL FIELD FOR PLACE IN UMBC TO MEET-UP (FOREIGNKEY)
    place = models.CharField(max_length=10, choices=UMBC_PLACES, null=True, blank=True)

    def __str__(self):
        return f"{self.sender} → {self.receiver} ({self.item})"
