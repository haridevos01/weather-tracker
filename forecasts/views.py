# Create your views here.
from datetime import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from .models import City, Forecast
from .forms import AddCityForm
from .services import geocode_city, fetch_daily_forecast, describe

FRESH_FOR_HOURS = 6

def city_list(request):
    form = AddCityForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        query = form.cleaned_data["name"].strip()
        geo = geocode_city(query)
        if not geo:
            messages.error(request, f"Could not find a city for '{query}'.")
        else:
            city, created = City.objects.get_or_create(
                name=geo["name"],
                defaults={
                    "country": geo["country"],
                    "latitude": geo["latitude"],
                    "longitude": geo["longitude"],
                },
            )
            if not created:
                # Update lat/lon/country if changed
                city.country = geo["country"]
                city.latitude = geo["latitude"]
                city.longitude = geo["longitude"]
                city.save()
            messages.success(request, f"{city} added/updated.")
            return redirect("city-detail", city_id=city.id)

    cities = City.objects.all().order_by("name")
    return render(request, "forecasts/city_list.html", {"form": form, "cities": cities})

def city_detail(request, city_id: int):
    city = get_object_or_404(City, id=city_id)
    now = timezone.now()

    # refresh cache if stale
    stale = (not city.last_refreshed) or ((now - city.last_refreshed).total_seconds() > FRESH_FOR_HOURS * 3600)
    if stale:
        data = fetch_daily_forecast(city.latitude, city.longitude, days=7)
        daily = data.get("daily", {})
        dates = daily.get("time", [])
        tmax = daily.get("temperature_2m_max", [])
        tmin = daily.get("temperature_2m_min", [])
        codes = daily.get("weathercode", [])

        # upsert forecasts
        for i, d in enumerate(dates):
            Forecast.objects.update_or_create(
                city=city, date=datetime.fromisoformat(d).date(),
                defaults={
                    "temp_min_c": tmin[i],
                    "temp_max_c": tmax[i],
                    "weather_code": codes[i],
                    "description": describe(codes[i]),
                }
            )
        city.last_refreshed = now
        city.save()

    forecasts = list(city.forecasts.all())[:7]
    return render(request, "forecasts/city_detail.html", {"city": city, "forecasts": forecasts})
