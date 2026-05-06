# payments/views.py
from django.shortcuts import render, get_object_or_404
from CarsApp.models import Car

def mpesa_pay(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    
    if request.method == "POST":
        phone = request.POST.get("phone")
        # TODO: add your actual Mpesa payment logic here
        return render(request, "payments/success.html", {"car": car})
    
    return render(request, "payments/pay.html", {"car": car})
