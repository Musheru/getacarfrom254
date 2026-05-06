from django.shortcuts import render
from .models import Car


def home(request):
    cars = Car.objects.all()
    return render(request, 'CarsApp1/home.html', {'cars': cars})
from django.shortcuts import render

def home(request):
    return render(request, 'CarsApp1/home.html')
from django.shortcuts import render
from .models import Car

def home(request):
    cars = Car.objects.all().order_by('-created_at')
    return render(request, 'CarsApp1/home.html', {'cars': cars})


