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

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Message

from django.http import JsonResponse

from marketplace_additem.models import Item
from .models import Message
from .forms import MessageForm


@login_required
def send_message(request, item_id, action_type):
    item = get_object_or_404(Item, id=item_id)

    receiver = item.user

    reply_to = request.GET.get("reply_to")

    if reply_to:
        from django.contrib.auth.models import User
        receiver = get_object_or_404(User, id=reply_to)

  
    next_url = request.GET.get("next", "home")

    if request.method == "POST":
        form = MessageForm(request.POST)

        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.receiver = receiver
            message.item = item

            
            if action_type == "buy":
                message.message_content = ("Hi, I would like to buy this item.\n\n" + message.message_content) 

            message.save()
            return redirect(next_url)

    else:
        form = MessageForm()

    return render(request, "marketplace_message.html", {"form": form, "item": item, "action_type": action_type})

@login_required
def mark_message_read(request, message_id):

    message = Message.objects.get(id=message_id, receiver=request.user)

    message.is_read = True
    message.save()

    return JsonResponse({"success": True})


@login_required
def delete_message(request, message_id):

    message = get_object_or_404(Message, id=message_id, sender=request.user
    )

    message.delete()

    return redirect('marketplace_profile:profile')