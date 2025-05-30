from django.apps import AppConfig


class CarsConfig(AppConfig):  # Renamed from Cars4YouConfig
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'cars'  # Changed from 'cars4you' to 'cars'
