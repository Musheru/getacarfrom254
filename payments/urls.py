# payments/urls.py 


from django.urls import path
from . import views

urlpatterns = [
    path('pay/<int:car_id>/', views.mpesa_pay, name='mpesa_pay'),
]

