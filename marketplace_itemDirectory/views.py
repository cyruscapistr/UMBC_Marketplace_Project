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