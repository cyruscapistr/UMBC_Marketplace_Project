from django.apps import AppConfig


class MarketpplaceSignupConfig(AppConfig):
  
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'marketplace_signup'

    def ready(self):
        import marketplace_signup.signals

    