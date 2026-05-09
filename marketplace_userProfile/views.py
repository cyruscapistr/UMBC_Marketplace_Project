from django.shortcuts import render, redirect
from django.views.generic import View
from django.contrib.auth.mixins import LoginRequiredMixin

from marketplace_message.models import Message
from marketplace_additem.models import Item


class MarketProfileView(LoginRequiredMixin, View):
    
    login_url = '/login/'

    unread_messages_count = Message.objects.filter(
        receiver=request.user,
        is_read=False
    ).count()

    def get(self, request, *args, **kwargs):

        if not request.user.is_authenticated:
            return redirect('login')

        user = request.user

        inbox_messages = Message.objects.select_related('sender', 'item').filter(receiver=user).order_by('-message_date')

        sent_messages = Message.objects.select_related('receiver', 'item').filter(sender=user).order_by('-message_date')

        items = Item.objects.filter(user=user).order_by('-created_at')

        context = {"inbox_messages": inbox_messages, "sent_messages": sent_messages, "items": items,}

       

        return render(request, 'marketplace_userProfile.html', context)