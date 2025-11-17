from django.db import models
from funsionariu.models import *

# Create your models here.

class ActiveManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(deleted_at__isnull=True)

class Kategoria(models.Model):
    kategoria = models.CharField(max_length=50, null=False, blank=False, verbose_name="Kategoria Lisensa")
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="kategoriacreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="kategoriaupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="kategoriadeletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        #template = '{0.name}'
        return self.kategoria
    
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
        verbose_name_plural='15-Dadus_Lisensan_Kategoria'

class Tipu(models.Model):
    kategoria = models.ForeignKey(Kategoria, on_delete=models.CASCADE, null=True)
    tipu = models.CharField(default='',max_length=50, null=False, blank=False, verbose_name="Tipu Lisensa")
    loron = models.CharField(default='',max_length=2, null=False, blank=False, verbose_name="Loron Lisensa")
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="tipulisensacreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="tipulisensaupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="tipulisensadeletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        #rez = self.tipu + ", loron " + self.loron
        return self.tipu
    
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
        verbose_name_plural='16-Dadus_Lisensa_Tipu'

class Lisensa(models.Model):
    funsionariu = models.ForeignKey(Funsionariu, on_delete=models.CASCADE, null=True)
    tipu = models.ForeignKey(Tipu, on_delete=models.CASCADE, null=False)
    loron_hahu = models.DateField(null=False, blank=False, verbose_name="Loron Hahu Lisensa")
    half_hahu = models.BooleanField(default=False, verbose_name="Loron Sorin Loraik")
    loron_hakotu = models.DateField(null=False, blank=False, verbose_name="Loron Hakotu Lisensa")
    half_hakotu = models.BooleanField(default=False, verbose_name="Loron Sorin Dader")
    total = models.FloatField(default=0.0)
    diresaun = models.CharField(default="", max_length=100, null=True, blank=True, verbose_name="Diresaun Durante Lisensa")
    status = models.BooleanField(default=True)
    obs = models.TextField(max_length=255, null=True, blank=True,verbose_name="Observasaun/ Delegasaun Serbisu")
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="lisensacreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="lisensaupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="lisensadeletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        rez = self.diresaun
        return rez
    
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
        verbose_name_plural='17-Dadus_Lisensa_Lisensa'