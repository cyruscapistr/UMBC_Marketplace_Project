from django import forms
from .models import BuyRequest
from django.utils import timezone


class BuyRequestForm(forms.ModelForm):

    class Meta:

        model = BuyRequest

        fields = [
            "message", 
            "place",
            "meeting_date",
            "meeting_time",
        ]

        widgets = {

            "message": forms.Textarea(attrs={
                "rows": 4,
                "placeholder": "Write your request..."
            }),

            "place": forms.Select(attrs={
                "class": "form-control"
            }),

             "meeting_date": forms.DateInput(attrs={
             "type": "date",
             "class": "form-control",
             "min": timezone.localdate().isoformat()
            }),

            "meeting_time": forms.TimeInput(attrs={
                "type": "time",
                "class": "form-control"
            }),

        }
    
    def clean_meeting_date(self):

        meeting_date = self.cleaned_data.get("meeting_date")

        if meeting_date < timezone.localdate():
            raise forms.ValidationError(
                "You cannot select a past date."
            )

        return meeting_date