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