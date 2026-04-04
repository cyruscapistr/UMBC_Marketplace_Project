from django.shortcuts import render, redirect
from django.views.generic import View
from django.contrib.auth.forms import UserCreationForm

# Create your views here.
class MarketLoginView(View):
    def get(self, request, *args, **kwargs):
        form = UserCreationForm()   
        context = {

             'form': form           

        }
        return render(request, 'marketplace_login.html', context)