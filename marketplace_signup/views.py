from django.shortcuts import render, redirect
from django.views.generic import View
from django.contrib.auth.forms import UserCreationForm

# Create your views here.
class MarketSignView(View):
    def get(self, request, *args, **kwargs):
        form = UserCreationForm()   
        context = {

             'form': form           

        }
        return render(request, 'marketplace_signup.html', context)
    

    def post(self, request, *args, **kwargs):  
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')

        return render(request, 'marketplace_signup.html', {'form': form})
    
