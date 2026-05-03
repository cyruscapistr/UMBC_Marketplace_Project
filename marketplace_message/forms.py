from django import forms
from .models import Message, Place


class MessageForm(forms.ModelForm):

   
    place = forms.ModelChoiceField(
        queryset=Place.objects.all().order_by('place_name'),
        required=False,
        empty_label="Select meeting place (optional)",
        label="Meeting Location"
    )

    class Meta:
        model = Message
        fields = ['message_content', 'place']
        widgets = {
            'message_content': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Write your message...'
            })
        }