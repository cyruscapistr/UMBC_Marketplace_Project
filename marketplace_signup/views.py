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

from django.shortcuts import render, redirect
from django.views.generic import View
from django.contrib import messages
from .forms import CustomUserCreationForm

# Create your views here.
class MarketSignView(View):

    def get(self, request, *args, **kwargs):

        form = CustomUserCreationForm()

       
        return render(request, 'marketplace_signup.html', {'form': form})
    

    def post(self, request, *args, **kwargs):  
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            messages.error(request, "Please fix the errors below.")
            form.save()
            messages.success(request, "Account created successfully!")
            return redirect('marketplace_login:login')

        return render(request, 'marketplace_signup.html', {'form': form})
    
