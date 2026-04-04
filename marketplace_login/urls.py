from django.urls import path
from .views import MarketLoginView

app_name="marketplace_login"

urlpatterns = [

    path('', MarketLoginView.as_view(), name="login")

]