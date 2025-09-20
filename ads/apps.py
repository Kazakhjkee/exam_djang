"""Django app config for ads."""
from django.apps import AppConfig

class AdsConfig(AppConfig):
    """App configuration for ads."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'ads'
    verbose_name = 'Доска объявлений'
