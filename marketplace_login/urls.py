from django.urls import path
from .views import MarketLoginView
from . import views

app_name="marketplace_login"

urlpatterns = [

    path('', MarketLoginView.as_view(), name="login"),
    path('profile/', views.profile_view, name='profile'),
    path('logout/', views.logout_view, name='logout'),

]