from django.apps import AppConfig


class MarketplaceAdditemConfig(AppConfig):
    name = 'marketplace_additem'

    def ready(self):
        import marketplace_additem.signals