from django.urls import path
from .views import (MarketBuyView, accept_request, decline_request, complete_sale)
from . import views 

app_name = "marketplace_buyRequest"

urlpatterns = [

    
    path('request/<int:item_id>/', MarketBuyView.as_view(), name='request_buy'),

    path('accept/<int:request_id>/', accept_request, name='accept_request'),

    path('decline/<int:request_id>/', decline_request, name='decline_request'),

    path('complete/<int:request_id>/', complete_sale, name='complete_sale'),

    path('delete/<int:request_id>/', views.delete_buy_request, name='delete_buy_request'),

]