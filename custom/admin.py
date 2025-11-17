from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import *
from import_export import resources

# Register your models here.
class DivizaunResource(resources.ModelResource):
    class Meta:
        model = Divizaun
class DivizaunAdmin(ImportExportModelAdmin):
    resource_class = DivizaunResource
admin.site.register(Divizaun, DivizaunAdmin)

class DepartamentuResource(resources.ModelResource):
    class Meta:
        model = Departamentu
class DepartamentuAdmin(ImportExportModelAdmin):
    resource_class = DepartamentuResource
admin.site.register(Departamentu, DepartamentuAdmin)

class FunsaunResource(resources.ModelResource):
    class Meta:
        model = Funsaun
class FunsaunAdmin(ImportExportModelAdmin):
    resource_class = FunsaunResource
admin.site.register(Funsaun, FunsaunAdmin)

class PozisaunResource(resources.ModelResource):
    class Meta:
        model = Pozisaun
class PozisaunAdmin(ImportExportModelAdmin):
    resource_class = PozisaunResource
admin.site.register(Pozisaun, PozisaunAdmin)

class MunisipiuResource(resources.ModelResource):
    class Meta:
        model = Munisipiu
class MunisipiuAdmin(ImportExportModelAdmin):
    resource_class = MunisipiuResource
admin.site.register(Munisipiu, MunisipiuAdmin)

class PostuResource(resources.ModelResource):
    class Meta:
        model = Postu
class PostuAdmin(ImportExportModelAdmin):
    resource_class = PostuResource
admin.site.register(Postu, PostuAdmin)

class SukuResource(resources.ModelResource):
    class Meta:
        model = Suku
class SukuAdmin(ImportExportModelAdmin):
    resource_class = SukuResource
admin.site.register(Suku, SukuAdmin)

class FeriaduResource(resources.ModelResource):
    class Meta:
        model = Feriadu
class FeriaduAdmin(ImportExportModelAdmin):
    resource_class = FeriaduResource
admin.site.register(Feriadu, FeriaduAdmin)
