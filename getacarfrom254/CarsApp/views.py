from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404
from .models import Car

def home(request):
    return render(request, 'CarsApp1/home.html')

def car_list(request):
    cars = Car.objects.filter(is_available=True)
    return render(request, 'CarsApp1/carlist.html', {'cars': cars})

def car_detail(request, slug):
    car = get_object_or_404(Car, slug=slug)
    return render(request, 'CarsApp1/car_detail.html', {'car': car})


