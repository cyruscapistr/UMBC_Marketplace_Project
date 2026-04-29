class IndexDBRouter:
    def db_for_read(self, model, **hints):
        if model._meta.app_label == "marketplace_additem" and model.__name__ == "ImageIndex":
            return "index_db"
        return "default"

    def db_for_write(self, model, **hints):
        if model._meta.app_label == "marketplace_additem" and model.__name__ == "ImageIndex":
            return "index_db"
        return "default"

    def allow_relation(self, obj1, obj2, **hints):
      
        return True

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if app_label == "marketplace_additem" and model_name == "imageindex":
            return db == "index_db"

      
        if db == "default":
            return True

        return False
    
    