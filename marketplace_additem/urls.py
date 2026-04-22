from django.urls import path
from .views import MarketAddItemView

app_name = "marketplace_additem"

urlpatterns = [
    path('', MarketAddItemView.as_view(), name="additem"),
]