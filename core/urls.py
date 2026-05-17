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

"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

from .views import HomeView

urlpatterns = [
    path('admin/', admin.site.urls),

     # ... other url patterns

    path('', HomeView.as_view(), name="home"),

    path('signup/',include( 'marketplace_signup.urls', namespace="marketplace_signup")),

    
    path('login/',include( 'marketplace_login.urls', namespace="marketplace_login")),

    
    path('profile/',include( 'marketplace_userProfile.urls', namespace="marketplace_profile")),


    path('additem/', include('marketplace_additem.urls')),


    path('search/', include('marketplace_searchitem.urls')),


    path("messages/", include("marketplace_message.urls")),


    path('buy-request/', include('marketplace_buyRequest.urls')),


    path("account-update/", include("marketplace_accountUpdate.urls")),
         
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)