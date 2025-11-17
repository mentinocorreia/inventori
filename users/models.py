from django.db import models
from django.contrib.auth.models import User
from funsionariu.views import Funsionariu


# Create your models here.
class Profile(models.Model):
	user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='user')
	firstname = models.CharField(max_length=200, null=True, verbose_name="Naran Propiu")
	lastname = models.CharField(max_length=200, null=True, verbose_name="Apelidu")
	pob = models.CharField(max_length=100, null=True, blank=True, verbose_name="Fatin Moris")
	dob = models.DateTimeField(null=True, blank=True, verbose_name="Data Moris")
	sex = models.CharField(choices=[('Mane','Mane'),('Feto','Feto')], max_length=10, null=True, verbose_name="Sexu")
	loginStatus = models.CharField(default="Logout", choices=[('Login','Login'),('Logout','Logout')], max_length=10, null=True, verbose_name="Login Status")
	is_active = models.BooleanField(default=True, null=True)
	image = models.ImageField(upload_to='Profile', null=True,blank=True)
	datetime = models.DateField(auto_now_add=True,null=True)
	user_created = models.ForeignKey(User, on_delete=models.CASCADE, null=True,related_name='user_created')
	hashed = models.CharField(max_length=32, null=True)

	def __str__(self):
		template = '{0.firstname} {0.lastname} ({0.user})'
		return template.format(self)
	class Meta:
		verbose_name_plural = '_01-Dadus_Profiles'


class DataBackup(models.Model):
	date = models.DateTimeField(auto_now_add=True,null=True)
	name = models.CharField(max_length=200, null=True, verbose_name="Naran")
	def __str__(self):
		template = '{0.name} | {0.date}'
		return template.format(self)
	class Meta:
		verbose_name_plural = '_02-Dadus_Data_Backup'

class LoginLog(models.Model):
	user = models.ForeignKey(User, on_delete=models.CASCADE,related_name='userlog')
	date = models.DateTimeField(auto_now_add=True,null=True)
	ip = models.CharField(max_length=200, null=True, verbose_name="IP address")
	def __str__(self):
		template = '{0.user} | {0.date}'
		return template.format(self)
	class Meta:
		verbose_name_plural = '_03-Dadus_Log_Login'


class UserFunsionariu(models.Model):
	funsionariu = models.ForeignKey(Funsionariu, on_delete=models.CASCADE,related_name='userFunsionariu')