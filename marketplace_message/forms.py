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

from django import forms
from .models import Message


class MessageForm(forms.ModelForm):

   
  
    class Meta:
        model = Message
        fields = ['message_content']
        widgets = {
            'message_content': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Write your message...'}),

        }