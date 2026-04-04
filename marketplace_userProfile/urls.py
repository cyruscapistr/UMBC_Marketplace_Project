from django.urls import path
from .views import MarketProfileView

app_name="marketplace_userProfile"

urlpatterns = [

    path('', MarketProfileView.as_view(), name="profile")

]