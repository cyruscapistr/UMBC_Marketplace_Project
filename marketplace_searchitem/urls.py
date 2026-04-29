from django.urls import path
from .views import MarketSearchView

urlpatterns = [
    path('', MarketSearchView.as_view(), name="search"),
]