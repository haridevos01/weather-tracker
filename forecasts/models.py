from django.db import models

# Create your models here.


class City(models.Model):
    name = models.CharField(max_length=100, unique=True)
    country = models.CharField(max_length=100, blank=True)
    latitude = models.FloatField()
    longitude = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    last_refreshed = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.name}{', ' + self.country if self.country else ''}"

class Forecast(models.Model):
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='forecasts')
    date = models.DateField()
    temp_min_c = models.FloatField()
    temp_max_c = models.FloatField()
    weather_code = models.IntegerField()  # Open-Meteo weathercode
    description = models.CharField(max_length=120, blank=True)

    class Meta:
        unique_together = ('city', 'date')
        ordering = ['date']

    def __str__(self):
        return f"{self.city} — {self.date}"
