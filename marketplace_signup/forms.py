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
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from .models import Profile, DEPARTMENT_CHOICES, ROLE_CHOICES


class CustomUserCreationForm(UserCreationForm):

    username = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={"placeholder": "Username"}),
        error_messages={"required": "Username is required"}
        )
    
    first_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={"placeholder": "First Name"}),
        error_messages={"required": "First name is required"}
        )
    
    last_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={"placeholder": "Last Name"}),
        error_messages={"required": "Last name is required"}
        )
    
    email = forms.EmailField(
        required=True,
         widget=forms.EmailInput(attrs={"placeholder": "UMBC Email"}),
        error_messages={"required": "Email is required"}
        )
    
    academic_dept = forms.ChoiceField(
        choices=[("", "- Select Department -")] + DEPARTMENT_CHOICES,
        error_messages={"required": "Please select a department"}
        )
    
    academic_role = forms.ChoiceField(
        choices=[("", "- Select Role -")] + ROLE_CHOICES,
        error_messages={"required": "Please select a role"}
        )

    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={"placeholder": "Password"}),
        error_messages={"required": "Password is required"}
        )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={"placeholder": "Confirm Password"}),
        error_messages={"required": "Confirm your password"}
    )

    def clean_password1(self):
        password1 = self.cleaned_data.get("password1")

        if password1:
            validate_password(password1)  # Django checks strength rules

        return password1


    def clean_password2(self):
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")

        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Passwords do not match.")

        return password2
    
    def clean_email(self):
        email = self.cleaned_data.get("email")

        if email:
            email = email.strip().lower()

            if not email.endswith("@umbc.edu"):
                raise forms.ValidationError("Use your UMBC email (username@umbc.edu).")

            if User.objects.filter(email=email).exists():
                raise forms.ValidationError("This email is already registered.")

        return email
    
    


    class Meta:
        model = User
        fields = ("username", 
                  "first_name", 
                  "last_name", 
                  "email", 
                  "academic_dept", 
                  "academic_role", 
                  "password1", 
                  "password2", )
        


    def save(self, commit=True):

        user = super().save(commit=False)

        user.email = self.cleaned_data["email"]
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
       

        if commit:
            user.save()

            # Save department in Profile
            Profile.objects.update_or_create(
                user=user,
                defaults={
                    "academic_dept": self.cleaned_data["academic_dept"],
                    "academic_role": self.cleaned_data["academic_role"],
                }
            )

        return user