from django.urls import path
from site_detail import views

urlpatterns = [
    path('',views.home),
    path('about',views.about),
    path('blog',views.blog),
    path('product',views.product),
]
