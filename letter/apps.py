


"""from django.apps import AppConfig

class YourAppConfig(AppConfig):
    name = 'letter'

    def ready(self):
        import letter.signals """
from django.apps import AppConfig

class YourAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'letter'  # change to your actual app name

    def ready(self):
        import letter.signals  # should be imported only here

