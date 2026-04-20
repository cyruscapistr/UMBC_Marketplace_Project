from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile, DEPARTMENT_CHOICES

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=100)
    last_name = forms.CharField(max_length=100)
    academic_dept = forms.ChoiceField(choices=DEPARTMENT_CHOICES)
    crecreated_user = forms.DateTimeField(required=False)

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email", "password1", "password2", "academic_dept")

    def save(self, commit=True):
        user = super().save(commit=False)

        user.email = self.cleaned_data["email"]
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        user.academic_dept = self.cleaned_data["academic_dept"]

        if commit:
            user.save()

            # Save department in Profile
            Profile.objects.update_or_create(
                user=user,
                defaults={
                    "academic_dept": self.cleaned_data["academic_dept"]
                }
            )

        return user