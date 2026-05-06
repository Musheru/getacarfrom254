from django.db import models

# Create your models here.
from django.db import models
from CarsApp.models import Car

class MpesaTransaction(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    checkout_request_id = models.CharField(max_length=100, null=True, blank=True)
    status = models.CharField(
        max_length=20,
        choices=[('pending','Pending'),('success','Success'),('failed','Failed')],
        default='pending'
    )
