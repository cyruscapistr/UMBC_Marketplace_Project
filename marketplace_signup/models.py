from django.db import models
from django.contrib.auth.models import User

DEPARTMENT_CHOICES = [
    ("CS", "Computer Science"),
    ("IS", "Information Systems"),
    ("ENG", "Engineering"),
    ("BUS", "Business"),
    ("BIO", "Biology"),
    ("OTHER", "Other"),
]

ROLE_CHOICES = [
    ("student", "Student"),
    ("docent", "Academic Docent"),
]

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    academic_dept = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES)
    academic_role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="student")

    def __str__(self):
      return self.user.username 
        