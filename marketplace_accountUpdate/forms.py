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
from django.contrib.auth.models import User
from django.contrib.auth.forms import PasswordChangeForm


class UpdateUserForm(forms.ModelForm):

    class Meta:
        model = User

        fields = [
            "first_name",
            "last_name",
            "email",
            "username"
        ]

        widgets = {
            "first_name": forms.TextInput(attrs={
                "placeholder": "First Name"
            }),

            "last_name": forms.TextInput(attrs={
                "placeholder": "Last Name"
            }),

            "email": forms.EmailInput(attrs={
                "placeholder": "Email"
            }),

            "username": forms.TextInput(attrs={
                "placeholder": "Username"
            }),
        }


class CustomPasswordChangeForm(PasswordChangeForm):

    old_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "placeholder": "Current Password"
        })
    )

    new_password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "placeholder": "New Password"
        })
    )

    new_password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "placeholder": "Confirm New Password"
        })
    )