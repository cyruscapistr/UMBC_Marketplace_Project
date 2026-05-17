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

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import update_session_auth_hash, logout
from django.contrib import messages

from .forms import (
    UpdateUserForm,
    CustomPasswordChangeForm
)


# UPDATE ACCOUNT INFO
@login_required
def update_account(request):

    if request.method == "POST":

        form = UpdateUserForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Account updated successfully."
            )

            return redirect(
                "marketplace_profile:profile"
            )

    else:

        form = UpdateUserForm(
            instance=request.user
        )

    return render(
        request,
        "marketplace_accountUpdate.html",
        {
            "form": form
        }
    )


# CHANGE PASSWORD
@login_required
def change_password(request):

    if request.method == "POST":

        form = CustomPasswordChangeForm(
            request.user,
            request.POST
        )

        if form.is_valid():

            user = form.save()

            update_session_auth_hash(
                request,
                user
            )

            messages.success(
                request,
                "Password changed successfully."
            )

            return redirect(
                "marketplace_profile:profile"
            )

    else:

        form = CustomPasswordChangeForm(
            request.user
        )

    return render(
        request,
        "marketplace_changePassword.html",
        {
            "form": form
        }
    )



@login_required
def delete_account(request):

    if request.method == "POST":

        user = request.user

        logout(request)

        user.delete()

        return redirect("home")

    return render(request, "marketplace_deleteAccount.html")