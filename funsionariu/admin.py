from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import *
from import_export import resources

# Register your models here.
class FunsionariuResource(resources.ModelResource):
    class Meta:
        model = Funsionariu
class FunsionariuAdmin(ImportExportModelAdmin):
    resource_class = FunsionariuResource
admin.site.register(Funsionariu, FunsionariuAdmin)

class FatinSerbisuResource(resources.ModelResource):
    class Meta:
        model = FatinSerbisu
class FatinSerbisuAdmin(ImportExportModelAdmin):
    resource_class = FatinSerbisuResource
admin.site.register(FatinSerbisu, FatinSerbisuAdmin)
