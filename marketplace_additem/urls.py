from django.urls import path
from .views import MarketAddItemView, delete_item

app_name = "marketplace_additem"

urlpatterns = [
    path('additem/', MarketAddItemView.as_view(), name="additem"),
    path('delete/<int:item_id>/', delete_item, name="delete_item"),
]