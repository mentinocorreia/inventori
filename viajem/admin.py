from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import *
from import_export import resources

# Register your models here.

class ViajemResource(resources.ModelResource):
    class Meta:
        model = Viajem
class ViajemAdmin(ImportExportModelAdmin):
    resource_class = ViajemResource
admin.site.register(Viajem, ViajemAdmin)

class RuteResource(resources.ModelResource):
    class Meta:
        model = Rute
class RuteAdmin(ImportExportModelAdmin):
    resource_class = RuteResource
admin.site.register(Rute, RuteAdmin)

class PessoalViajemResource(resources.ModelResource):
    class Meta:
        model = PessoalViajem
class PessoalViajemAdmin(ImportExportModelAdmin):
    resource_class = PessoalViajemResource
admin.site.register(PessoalViajem, PessoalViajemAdmin)