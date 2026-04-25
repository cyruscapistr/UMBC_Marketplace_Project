from django.urls import path
from .views import ItemSearchView


app_name = "marketplace_booksdirectory"

urlpatterns = [
    path("", ItemSearchView.as_view(), name="itemsearch"),
]