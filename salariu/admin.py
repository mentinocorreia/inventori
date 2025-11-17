from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import *
from import_export import resources

# Register your models here.

class HierarkiaResource(resources.ModelResource):
    class Meta:
        model = Hierarkia
class HierarkiaAdmin(ImportExportModelAdmin):
    resource_class = HierarkiaResource
admin.site.register(Hierarkia, HierarkiaAdmin)

class NivelResource(resources.ModelResource):
    class Meta:
        model = Nivel
class NivelAdmin(ImportExportModelAdmin):
    resource_class = NivelResource
admin.site.register(Nivel, NivelAdmin)

class GrauResource(resources.ModelResource):
    class Meta:
        model = Grau
class GrauAdmin(ImportExportModelAdmin):
    resource_class = GrauResource
admin.site.register(Grau, GrauAdmin)

class SalariuResource(resources.ModelResource):
    class Meta:
        model = Salariu
class SalariuAdmin(ImportExportModelAdmin):
    resource_class = SalariuResource
admin.site.register(Salariu, SalariuAdmin)
