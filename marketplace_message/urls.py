from django.urls import path
from .views import send_message, mark_message_read
from . import views 


app_name = "marketplace_message"

urlpatterns = [
    
    path('send/<int:item_id>/<str:action_type>/', send_message, name='send'),

    path('read/<int:message_id>/', mark_message_read, name='mark_read'),

    path('delete/<int:message_id>/', views.delete_message, name='delete_message'),

    path('delete/<int:message_id>/', views.delete_message, name='delete_message'),

]