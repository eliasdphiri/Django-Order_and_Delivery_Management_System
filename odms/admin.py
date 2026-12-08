from django.conf import settings
from django.contrib import admin
from .models import Product, Order
from .models import Salesrep, Stkitem, Tills, Whsemst, Whsestk, Etblwhsetransferbatchlines, Etblwhsetransferbatches

admin.site.site_header = 'ODMS Admin Panel'


class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'weight')
    list_filter = ['category']


class OrderAdmin(admin.ModelAdmin):
    list_display = ('product', 'customer', 'order_quantity', 'priority', 'date')
    list_filter = ['priority', 'channel', 'route']


class ErpReadOnlyAdmin(admin.ModelAdmin):
    """
    The ERP tables belong to the external system, so they are view only here.
    """

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


# Register your models here.

admin.site.register(Product, ProductAdmin)
admin.site.register(Order, OrderAdmin)

# The ERP tables only exist in the external SQL Server database.
if settings.SAGEODMS_ENABLED:
    admin.site.register(
        [Salesrep, Stkitem, Tills, Whsemst, Whsestk,
         Etblwhsetransferbatchlines, Etblwhsetransferbatches],
        ErpReadOnlyAdmin,
    )
