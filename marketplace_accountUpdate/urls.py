from django.urls import path

from . import views

app_name = "marketplace_accountUpdate"

urlpatterns = [

    path("update/", views.update_account, name="update_account"),

    path("change-password/", views.change_password, name="change_password"),

    path("delete/", views.delete_account, name="delete_account"),
]