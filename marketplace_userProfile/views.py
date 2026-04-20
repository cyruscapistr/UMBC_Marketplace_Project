from django.shortcuts import render, redirect
from django.views.generic import View

# Create your views here.
class MarketProfileView(View):
    def get(self, request, *args, **kwargs): 
        context = {
        

        }
        return render(request, 'marketplace_userProfile.html', context)