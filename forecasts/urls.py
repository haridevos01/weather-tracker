from django.urls import path
from . import views

urlpatterns = [
    path('', views.city_list, name='city-list'),  # now root of app shows city list
    path('city/<int:city_id>/', views.city_detail, name='city-detail'),
]
