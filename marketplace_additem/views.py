from django.shortcuts import render, redirect
from django.views.generic import View
from .forms import CustomItemCreationForm

class MarketAddItemView(View):

    def get(self, request, *args, **kwargs):
        form = CustomItemCreationForm()
        return render(request, 'marketplace_additem.html', {'form': form})

    def post(self, request, *args, **kwargs):
        form = CustomItemCreationForm(request.POST)

        if form.is_valid():
            item = form.save(commit=False)
            item.user = request.user   
            item.save()

            return redirect('marketplace_userProfile:profile')

        return render(request, 'marketplace_additem.html', {'form': form})