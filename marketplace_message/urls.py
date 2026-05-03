from django.urls import path
from .views import send_message

app_name = "marketplace_message"

urlpatterns = [

    path('send/<int:item_id>/<str:action_type>/', send_message, name='send'),
    
]