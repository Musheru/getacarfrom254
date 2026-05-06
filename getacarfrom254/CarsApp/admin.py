from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Car, CarImage

class CarImageInline(admin.TabularInline):
    model = CarImage
    extra = 1

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('title', 'brand', 'year', 'price', 'is_available')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [CarImageInline]
