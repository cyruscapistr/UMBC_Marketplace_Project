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
from django.contrib.auth.mixins import LoginRequiredMixin

from marketplace_message.models import Message
from marketplace_additem.models import Item
from marketplace_buyRequest.models import BuyRequest


class MarketProfileView(LoginRequiredMixin, View):
    
    login_url = '/login/'

    

    def get(self, request, *args, **kwargs):

        if not request.user.is_authenticated:
            return redirect('login')

        user = request.user

        inbox_messages = Message.objects.select_related('sender', 'item').filter(receiver=user).order_by('-message_date')

        sent_messages = Message.objects.select_related('receiver', 'item').filter(sender=user).order_by('-message_date')

        items = Item.objects.filter(user=user).order_by('-created_at')

        unread_messages_count = Message.objects.filter(receiver=user, is_read=False).count()

        buy_requests = BuyRequest.objects.filter(seller=request.user).order_by('-request_date')

        context = {
            "inbox_messages": inbox_messages, 
            "sent_messages": sent_messages, 
            "items": items,
            "unread_messages_count": unread_messages_count,
            "buy_requests": buy_requests,
        }

        

        
        return render(request, 'marketplace_userProfile.html', context)