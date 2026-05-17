#--------------------------------------------------------------------
#  UMBC MARKETPLACE PROJECT
#  Iris Melca Román Llanos
#  Cyrus Capistrano
#  Malek Hammad
#  Group #2 – Sapphire Group
#
#  Software Engineering, University of Maryland, Baltimore County
#  SENG 645 Advanced Software Engineering
#  Dr. Mohammad Samarah, Instructor
#  SPRING SEMESTER 2026
#----------------------------------------------------------------------

from django.urls import path
from .views import MarketLoginView
from . import views

app_name="marketplace_login"

urlpatterns = [

    path('', MarketLoginView.as_view(), name="login"),
    path('profile/', views.profile_view, name='profile'),
    path('logout/', views.logout_view, name='logout'),

]