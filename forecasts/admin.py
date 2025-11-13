# Register your models here.
from django.contrib import admin
from .models import City, Forecast

@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ("name", "country", "latitude", "longitude", "last_refreshed")
    search_fields = ("name", "country")

@admin.register(Forecast)
class ForecastAdmin(admin.ModelAdmin):
    list_display = ("city", "date", "temp_min_c", "temp_max_c", "description")
    list_filter = ("city", "date")
