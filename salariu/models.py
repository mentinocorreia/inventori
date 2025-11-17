from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# Create your models here.

class ActiveManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(deleted_at__isnull=True)


# Klase Hierarkia
class Hierarkia(models.Model):
    hierarkia = models.CharField(max_length=100, null=False, blank=False)
    sigla = models.CharField(max_length=10, null=True, blank=True)
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="hierarkiacreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="hierarkiapdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="hierarkiadeletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        #template = '{0.name}'
        return self.hierarkia
    
    def soft_delete(self, user):
        self.deleted_at = str(timezone.now())
        self.deleted_by = user
        self.save()

    def undelete(self):
        self.deleted_at = None
        self.deleted_by = None
        self.save()

    def hard_delete(self):
        super().delete()

    objects = models.Manager()  # The default manager
    active_objects = ActiveManager()

    class Meta:
        verbose_name_plural='09-Dadus_Salariu_Hierarkia'

# Klase Grau
class Grau(models.Model):
    hierarkia = models.ForeignKey(Hierarkia, on_delete=models.CASCADE, null=True)
    grau = models.CharField(max_length=20, null=False, blank=False)
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="graucreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="graupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="graudeletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        #template = '{0.name}'
        return self.grau
    
    def soft_delete(self, user):
        self.deleted_at = str(timezone.now())
        self.deleted_by = user
        self.save()

    def undelete(self):
        self.deleted_at = None
        self.deleted_by = None
        self.save()

    def hard_delete(self):
        super().delete()

    objects = models.Manager()  # The default manager
    active_objects = ActiveManager()

    class Meta:
        verbose_name_plural='11-Dadus_Salariu_Grau'

# Klase Nivel
class Nivel(models.Model):
    hierarkia = models.ForeignKey(Hierarkia, on_delete=models.CASCADE, null=True)
    grau = models.ForeignKey(Grau, on_delete=models.CASCADE, null=True)
    nivel = models.CharField(max_length=50, null=False, blank=False)
    sigla = models.CharField(max_length=2, null=True, blank=True)
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="nivelcreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="nivelupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="niveldeletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        #template = '{0.name}'
        return self.nivel
    
    def soft_delete(self, user):
        self.deleted_at = str(timezone.now())
        self.deleted_by = user
        self.save()

    def undelete(self):
        self.deleted_at = None
        self.deleted_by = None
        self.save()

    def hard_delete(self):
        super().delete()

    objects = models.Manager()  # The default manager
    active_objects = ActiveManager()

    class Meta:
        verbose_name_plural='10-Dadus_Salariu_Nivel'

# Klase Salariu
class Salariu(models.Model):
    hierarkia = models.ForeignKey(Hierarkia, on_delete=models.CASCADE, null=True)
    grau = models.ForeignKey(Grau, on_delete=models.CASCADE, null=True)
    nivel = models.ForeignKey(Nivel, on_delete=models.CASCADE, null=True)
    eskalaun = models.CharField(max_length=1, null=True, blank=True)
    salariu = models.DecimalField(max_digits=7, decimal_places=2, null=False, blank=False)
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="salariucreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="salariuupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="salariudeletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        #template = '{0.name}'
        return str(self.salariu)
    
    def soft_delete(self, user):
        self.deleted_at = str(timezone.now())
        self.deleted_by = user
        self.save()

    def undelete(self):
        self.deleted_at = None
        self.deleted_by = None
        self.save()

    def hard_delete(self):
        super().delete()

    objects = models.Manager()  # The default manager
    active_objects = ActiveManager()

    class Meta:
        verbose_name_plural='12-Dadus_Salariu_Salariu'
