from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('',views.home),
    path('about',views.about),
    path('bolg',views.blog),
    path('product',views.product),
]
