from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import *
from import_export import resources

# Register your models here.
class KategoriaResource(resources.ModelResource):
    class Meta:
        model = Kategoria
class KategoriaAdmin(ImportExportModelAdmin):
    resource_class = KategoriaResource
admin.site.register(Kategoria, KategoriaAdmin)

class TipuResource(resources.ModelResource):
    class Meta:
        model = Tipu
class TipuAdmin(ImportExportModelAdmin):
    resource_class = TipuResource
admin.site.register(Tipu, TipuAdmin)

class LisensaResource(resources.ModelResource):
    class Meta:
        model = Lisensa
class LisensaAdmin(ImportExportModelAdmin):
    resource_class = LisensaResource
admin.site.register(Lisensa, LisensaAdmin)
