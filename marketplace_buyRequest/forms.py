from django import forms
from .models import BuyRequest


class BuyRequestForm(forms.ModelForm):

    class Meta:

        model = BuyRequest

        fields = ['message', 'place']

        widgets = {

            'message': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Write your request...'
            }),

            'place': forms.Select(attrs={
                'class': 'form-control'
            })

        }