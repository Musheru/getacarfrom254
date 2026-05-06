# getacarfrom254/urls.py
from django.contrib import admin
from django.urls import path, include
from CarsApp import views as car_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', car_views.home, name='home'),
    path('payments/', include('payments.urls')),  # include payment URLs
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
