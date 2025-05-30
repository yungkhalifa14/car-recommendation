from django.urls import path
from . import views

urlpatterns = [
    path('', views.car_input, name="car_input"),        # Renamed view
    path('results/', views.car_results, name="car_results")  # Renamed view
]
