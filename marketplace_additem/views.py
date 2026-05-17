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
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin

from .forms import CustomItemCreationForm
from .models import Item


#---------------------------------- ADD ITEM VIEW -------------------------------------

class MarketAddItemView(LoginRequiredMixin, View):
    template_name = "marketplace_additem.html"

    def get(self, request):
        form = CustomItemCreationForm()
        return render(request, self.template_name, {"form": form})

    def post(self, request):
        form = CustomItemCreationForm(request.POST, request.FILES)

        if form.is_valid():
            form.save(user=request.user)
            return redirect("marketplace_userProfile:profile")

        return render(request, self.template_name, {"form": form})

#-------------------------------- DELETE ITEM VIEW -----------------------------------

def delete_item(request, item_id):
    item = get_object_or_404(Item, id=item_id, user=request.user)
    item.delete()
    
    return redirect("marketplace_userProfile:profile")

#-------------------------------- EDIT ITEM VIEW -----------------------------------
def edit_item(request, item_id):
    item = get_object_or_404(Item, id=item_id, user=request.user)

    if request.method == "POST":
        form = CustomItemCreationForm(
            request.POST,
            request.FILES,
            instance=item
        )

        if form.is_valid():
            form.save(user=request.user)
            return redirect("marketplace_userProfile:profile")

    else:
        form = CustomItemCreationForm(instance=item)

    return render(request, "marketplace_additem.html", {"form": form, "edit_mode": True, "item": item,})
