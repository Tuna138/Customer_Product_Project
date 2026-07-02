from django.http import HttpResponse

def home(request):
    return HttpResponse("Internship Project is Starting")

from django.shortcuts import render
from .models import Customer, Product

def home(request):
    customers= Customer.objects.all()
    products = Product.objects.all()

    return render(request, "home.html", {
        "customers": customers,
        "products": products
    } )
