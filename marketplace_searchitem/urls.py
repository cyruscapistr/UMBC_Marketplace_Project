from django.urls import path
from .views import MarketSearchView

app_name = "marketplace_searchitem"

urlpatterns = [
    
    path('', MarketSearchView.as_view(), name="search"),
]