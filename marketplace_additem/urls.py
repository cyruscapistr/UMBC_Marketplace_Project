from django.urls import path
from .views import MarketAddItemView, delete_item, edit_item

app_name = "marketplace_additem"

urlpatterns = [
    path('additem/', MarketAddItemView.as_view(), name="additem"),
    path('delete/<int:item_id>/', delete_item, name="delete_item"),
    path('edititem/<int:item_id>/', edit_item, name = "edit_item"),
]