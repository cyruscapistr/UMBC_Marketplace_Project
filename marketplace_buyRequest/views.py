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

from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

from marketplace_additem.models import Item
from .models import BuyRequest
from .forms import BuyRequestForm



########## The following is the Request-To-Buy form View ##########
class MarketBuyView(LoginRequiredMixin, View):

    login_url = "/login/"

    def get(self, request, item_id):

        item = get_object_or_404(Item, id=item_id)

        if (item.user == request.user):
            return render(request, "marketplace_buyRequest.html", 
                {"popup_error": "You cannot buy your own item.", "redirect_url": "/search/"
                })

        form = BuyRequestForm()

        return render(request, "marketplace_buyRequest.html", {"form": form, "item": item})

    def post(self, request, item_id):

        item = get_object_or_404(Item, id=item_id)

        if (item.user == request.user):
            return render(request, "marketplace_buyRequest.html", 
                {"popup_error": "You cannot buy your own item.", "redirect_url": "/search/"
                })

        form = BuyRequestForm(request.POST)

        if form.is_valid():

            buy_request = form.save(commit=False)

            buy_request.buyer = request.user
            buy_request.seller = item.user
            buy_request.item = item

            buy_request.save()

            return redirect("marketplace_profile:profile")

        return render(request,
            "marketplace_buyRequest.html",
            {
                "form": form,
                "item": item
            }
        )
    
########## The following the Accept/Decline/Complete Buy Request View ##########

@login_required
def accept_request(request, request_id):

    buy_request = get_object_or_404(
        BuyRequest,
        id=request_id
    )

    # ONLY SELLER CAN ACCEPT
    if request.user != buy_request.seller:
        return redirect("home")

    buy_request.status = "ACCEPTED"
    buy_request.save()

    # MARK ITEM AS ON HOLD
    item = buy_request.item
    item.is_on_hold = True
    item.save()

    return redirect("marketplace_profile:profile")


# DECLINE BUY REQUEST
@login_required
def decline_request(request, request_id):

    buy_request = get_object_or_404(
        BuyRequest,
        id=request_id
    )

    if request.user != buy_request.seller:
        return redirect("home")

    buy_request.status = "DECLINED"
    buy_request.save()

    return redirect("marketplace_profile:profile")


# COMPLETE SALE
@login_required
def complete_sale(request, request_id):

    buy_request = get_object_or_404(
        BuyRequest,
        id=request_id
    )

    if request.user != buy_request.seller:
        return redirect("home")

    buy_request.status = "COMPLETED"
    buy_request.save()

    # DELETE ITEM AFTER SALE
    #buy_request.item.delete()  ######CHECK --THIS LINE IS DELETING EVERYTHING FROM THE ITEM AFTER COMPLETE BUTTON IS PRESSED...

    item = buy_request.item
    item.is_sold = True
    item.is_on_hold = False

    item.save()
    
    return redirect("marketplace_profile:profile")


@login_required
def delete_buy_request(request, request_id):

    buy_request = get_object_or_404(BuyRequest, id=request_id)

  
    if request.user not in [buy_request.buyer, buy_request.seller]:
        return HttpResponseForbidden("You are not allowed to delete this request")

    buy_request.delete()

    return redirect("marketplace_profile:profile")