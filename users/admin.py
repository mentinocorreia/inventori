from django.contrib import admin
from .models import Profile,DataBackup,LoginLog
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from django.contrib.auth.models import User,Group
from django.contrib.auth.admin import UserAdmin

# Register your models here.
class ProfileResource(resources.ModelResource):
    class Meta:
        model = Profile
class ProfileAdmin(ImportExportModelAdmin):
    resource_class = ProfileResource
admin.site.register(Profile, ProfileAdmin)

class LoginLogResource(resources.ModelResource):
    class Meta:
        model = LoginLog
class LoginLogAdmin(ImportExportModelAdmin):
    resource_class = LoginLogResource
admin.site.register(LoginLog, LoginLogAdmin)

class DataBackupResource(resources.ModelResource):
    class Meta:
        model = DataBackup
class DataBackupAdmin(ImportExportModelAdmin):
    resource_class = DataBackupResource
admin.site.register(DataBackup, DataBackupAdmin)

class UserResource(resources.ModelResource):
    class Meta:
        model = User
class UserAdmin(ImportExportModelAdmin):
    resource_class = UserResource

admin.site.unregister(User)
admin.site.register(User, UserAdmin)

class GroupResource(resources.ModelResource):
    class Meta:
        model = Group
class GroupAdmin(ImportExportModelAdmin):
    resource_class = GroupResource

admin.site.unregister(Group)
admin.site.register(Group, GroupAdmin)