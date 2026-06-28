from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    
    context = {
        
    }

    return render(request, "site_detail/home.html", context)

def about(request):
    
    context = {
        
    }

    return render(request, "site_detail/about.html", context)

def blog(request):
    
    context = {
        
    }

    return render(request, "site_detail/blog.html", context)

def product(request):
    
    context = {
        
    }

    return render(request, "site_detail/product.html", context)
