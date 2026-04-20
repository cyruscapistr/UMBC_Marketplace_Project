from django.urls import path
from .views import MarketSignView

app_name="marketplace_signup"

urlpatterns = [

    path('', MarketSignView.as_view(), name="signup")

]