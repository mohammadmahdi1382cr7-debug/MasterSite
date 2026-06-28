from django.shortcuts import render
from django.http import HttpResponse

def home(request):

    return render(request, "site_detail/home.html", context = {"title":"AboutMe --help"})

def about(request):
    
    return render(request, "site_detail/about.html", context = {"title":"MyBlog --help"})

def blog(request):
    
    return render(request, "site_detail/blog.html", context = {"title":"ProductBlog --help"})

def product(request):
    
    return render(request, "site_detail/product.html", context = {"title":"AvalableProduct --help"})
