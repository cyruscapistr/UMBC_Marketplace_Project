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

    

# MESSAGE TABLE
class Message(models.Model):

    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages')
    item = models.ForeignKey(Item, on_delete=models.CASCADE)

    message_content = models.TextField()
    message_date = models.DateTimeField(auto_now_add=True)
    
    is_read = models.BooleanField(default=False)



    def __str__(self):
        return f"{self.sender} → {self.receiver} ({self.item})"
