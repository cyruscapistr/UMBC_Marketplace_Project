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

from django.http import HttpResponse
from django.views.generic import ListView
from marketplace_additem.models import Item

# Create your views here.
class ItemSearchView(ListView):
    model = Item
    template_name = "marketplace_userProfile.html"
    context_object_name = "items"
    
    def get_queryset(self):
        queryset = Item.objects.all()

        category = self.request.GET.get("category")
        search = self.request.GET.get("q")

        if category:
            queryset = queryset.filter(category=category)

        if search:
            queryset = queryset.filter(title__icontains=search)

        return queryset