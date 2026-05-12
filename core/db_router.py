class IndexDBRouter:

    def db_for_read(self, model, **hints):
        if model.__name__ == "ImageIndex":
            return "index_db"
        return "default"

    def db_for_write(self, model, **hints):
        if model.__name__ == "ImageIndex":
            return "index_db"
        return "default"

    def allow_relation(self, obj1, obj2, **hints):
        return True

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if model_name == "imageindex":
            return db == "index_db"

        return db == "default"
    
    


    
    