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

from . import views

app_name = "marketplace_accountUpdate"

urlpatterns = [

    path("update/", views.update_account, name="update_account"),

    path("change-password/", views.change_password, name="change_password"),

    path("delete/", views.delete_account, name="delete_account"),
]