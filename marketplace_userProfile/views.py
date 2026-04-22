from django.shortcuts import render, redirect
from django.views.generic import View
from marketplace_userProfile.models import Message
from marketplace_additem.models import Item 



# Create your views here.
class MarketProfileView(View):
    login_url = '/login/'  # optional

    def get(self, request, *args, **kwargs): 

        

        inbox_messages = Message.objects.filter(receiver=request.user)
        sent_messages = Message.objects.filter(sender=request.user)

        items = Item.objects.filter(user=request.user).order_by('-created_at')

        context = {

        "inbox_messages": inbox_messages,
        "sent_messages": sent_messages,
        "items": items, 

        }
        return render(request, 'marketplace_userProfile.html', context)