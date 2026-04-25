from django.http import HttpResponse
from django.views.generic import ListView
from marketplace_additem.models import Item

'''
class DisplayBookDirectory(ListView):
    model = Item #References Items from 'marketplace_additem.models.py'
    template_name = "marketplace_bookstoredirectory.html" #Renders this to html file....
    context_object_name = "books" #Within the html template,  books == Item.objects.filter(category...)

    def get_queryset(self):
        return Item.objects.filter(category="BOOKS")
    
class DisplayAll(ListView):
    model = Item
    template_name = "marketplace_bookstoredirectory.html"
    context_object_name = "items"

    #def get_queryset(self): Redundant since this form already return Item.objects.all()
    #    return Item.objects.all

class DisplayElectronics(ListView):
    model = Item #References Items from 'marketplace_additem.models.py'
    template_name = "marketplace_bookstoredirectory.html" #Renders this to html file....
    context_object_name = "electronics" #Within the html template,  electronics == Item.objects.filter(category...)

    def get_queryset(self):
        return Item.objects.filter(category="ELECTRONICS")
    
class DisplayEquipment(ListView):
    model = Item #References Items from 'marketplace_additem.models.py'
    template_name = "marketplace_bookstoredirectory.html" #Renders this to html file....
    context_object_name = "equipment" #Within the html template,  equipment == Item.objects.filter(category...)

    def get_queryset(self):
        return Item.objects.filter(category="EQUIPMENT")
'''

class ItemSearchView(ListView):
    model = Item
    template_name = "marketplace_bookstoredirectory.html"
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
