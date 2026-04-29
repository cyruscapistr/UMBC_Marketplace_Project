class IndexDBRouter:

    def db_for_read(self, model, **hints):
        if model._meta.model_name == "imageindex":
            return "index_db"
        return "default"

    def db_for_write(self, model, **hints):
        if model._meta.model_name == "imageindex":
            return "index_db"
        return "default"

    def allow_relation(self, obj1, obj2, **hints):
        # Only allow relations within same DB
        db_set = {obj1._state.db, obj2._state.db}
        return len(db_set) == 1

    def allow_migrate(self, db, app_label, model_name=None, **hints):

        # FORCE ImageIndex into index_db ONLY
        if model_name == "imageindex":
            return db == "index_db"

        # ALL marketplace app models go to default DB
        if app_label == "marketplace_additem":
            return db == "default"

        # Prevent accidental migrations elsewhere
        return False
    
    


    
    