from django import forms
from .models import Message


class MessageForm(forms.ModelForm):

   
  
    class Meta:
        model = Message
        fields = ['message_content']
        widgets = {
            'message_content': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Write your message...'}),

        }