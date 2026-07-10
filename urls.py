"""blogg URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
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
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('registration/', views.registration),
    path('visitor_registration/', views.visitor_registration),
    path('login/', views.login),
    path('admin_home/', views.admin_home),
    path('author_home/', views.author_home),
    path('visitor_home/', views.visitor_home),
    path('adminview_category/', views.adminview_category),
    path('adminview_content/', views.adminview_content),
    path('delete_category/<int:id>/', views.delete_category),
    path('delete_content/<int:id>/', views.delete_content),
    path('adminview_comments/', views.adminview_comments),
    path('verify_author/', views.verify_author),
    path('verified_author/', views.verified_author),
    path('authorview_category/', views.authorview_category),
    path('authoradd_category/', views.authoradd_category),
    path('authoradd_content/', views.authoradd_content),
    path('update_content/<id>', views.update_content),
    path('authorview_content/', views.authorview_content),
    path('authorview_comments/', views.authorview_comments),
    path('visitoradd_comments/<id>', views.visitoradd_comments),
    path('visitorview_category/', views.visitorview_category),
    path('visitorview_content/', views.visitorview_content),
    path('visitorview_comments/', views.visitorview_comments),
    path('approve_author/<int:id>/', views.approve_author),
    path('reject_author/<int:id>/', views.reject_author),
    path('author_editprofile/', views.author_editprofile),
    path('author_changepassword/', views.author_changepassword),
    path('visitor_editprofile/', views.visitor_editprofile),
    path('visitor_changepassword/', views.visitor_changepassword),
    path('chatbot/', views.chatbot),
    path('chat/', views.chat),


]