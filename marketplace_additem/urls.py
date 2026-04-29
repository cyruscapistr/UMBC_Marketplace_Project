from django.urls import path
from . import views

app_name = "marketplace_additem"

urlpatterns = [
    path('', views.MarketAddItemView.as_view(), name="additem"),
]