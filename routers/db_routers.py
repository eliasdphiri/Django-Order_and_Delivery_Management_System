from django.conf import settings


class AuthRouter:
    """
    A router to control all database operations on models in the
    auth, contenttypes, admin, sessions and user applications.

    These applications always live in the local 'default' database.
    """
    route_app_labels = {'auth', 'contenttypes', 'admin', 'sessions', 'user'}

    def db_for_read(self, model, **hints):
        """
        Attempts to read auth and contenttypes models go to default.
        """
        if model._meta.app_label in self.route_app_labels:
            return 'default'
        return None

    def db_for_write(self, model, **hints):
        """
        Attempts to write auth and contenttypes models go to default.
        """
        if model._meta.app_label in self.route_app_labels:
            return 'default'
        return None

    def allow_relation(self, obj1, obj2, **hints):
        """
        Allow relations if a model in the auth or contenttypes apps is
        involved.
        """
        if (
            obj1._meta.app_label in self.route_app_labels or
            obj2._meta.app_label in self.route_app_labels
        ):
            return True
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """
        Make sure the auth and contenttypes apps only appear in the
        'default' database.
        """
        if app_label in self.route_app_labels:
            return db == 'default'
        return None


class sageodmsRouter:
    """
    A router for the odms application.

    The odms app has two kinds of models:

    * managed models (Product, Order) that are created by migrations and
      stored in the local 'default' database;
    * unmanaged models that mirror tables of the external ERP database.

    When the external SQL Server database is configured (see
    SAGEODMS_ENABLED in settings) the unmanaged models are routed to the
    'sageodms' database. Without it everything stays on 'default', so the
    project runs on SQLite alone.

    Migrations are never applied to 'sageodms': its schema belongs to the
    ERP system.
    """
    route_app_labels = {'odms'}
    erp_db = 'sageodms'

    def _erp_enabled(self):
        return getattr(settings, 'SAGEODMS_ENABLED', False)

    def _db_for_model(self, model):
        if model._meta.app_label in self.route_app_labels:
            if not model._meta.managed and self._erp_enabled():
                return self.erp_db
            return 'default'
        return None

    def db_for_read(self, model, **hints):
        return self._db_for_model(model)

    def db_for_write(self, model, **hints):
        return self._db_for_model(model)

    def allow_relation(self, obj1, obj2, **hints):
        if (
            obj1._meta.app_label in self.route_app_labels or
            obj2._meta.app_label in self.route_app_labels
        ):
            return True
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if db == self.erp_db:
            return False
        if app_label in self.route_app_labels:
            return db == 'default'
        return None
