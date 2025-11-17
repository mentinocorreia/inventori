from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from funsionariu.models import Funsionariu
from custom.models import Munisipiu

# Create your models here.

class ActiveManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(deleted_at__isnull=True)
    
class Viajem(models.Model):
    viajem = models.CharField(max_length=255, null=True, blank=True)
    loron_hahu = models.DateField(null=True,blank=True,verbose_name="Loron Hahu")
    loron_remata = models.DateField(null=True,blank=True,verbose_name="Loron Remata")
    total = models.FloatField(default=0.0)
    responsavel = models.ForeignKey(Funsionariu, on_delete=models.CASCADE, null=True,blank=True,related_name="responsavels")
    marka = models.CharField(max_length=255, null=True, blank=True, verbose_name="Marka no Modelu Transporte")
    xapa = models.CharField(max_length=255, null=True, blank=True, verbose_name="Xapa Matrikula")
    kombustivel = models.CharField(max_length=255, null=True, blank=True, verbose_name="Kustu Kombustivel")
    obs = models.TextField(max_length=255, null=True, blank=True,verbose_name="Observasaun")
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="atividadecreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="atividadeupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="atividadedeletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        #template = '{0.name}'
        return self.viajem
    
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
        verbose_name_plural='18-Dadus_Viajem_Viajem'

class Rute(models.Model):
    viajem = models.ForeignKey(Viajem, related_name="ruteviajem_set", on_delete=models.CASCADE, null=True,blank=True)
    fatin_orijem = models.ForeignKey(Munisipiu, on_delete=models.CASCADE, null=True,blank=True,related_name="orijem_fatin")
    fatin_destinasaun = models.ForeignKey(Munisipiu, on_delete=models.CASCADE, null=True,blank=True,related_name="destinasaun_fatin")
    loron_viajem = models.DateField(null=True,blank=True,verbose_name="Loron Viajem")
    objetivu = models.CharField(max_length=255, null=False, blank=False, verbose_name="Objetivu")
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="viajemcreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="viajemupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="viajemdletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        #template = '{0.name}'
        return self.objetivu
    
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
        verbose_name_plural='19-Dadus_Viajem_Rute'

class PessoalViajem(models.Model):
    viajem = models.ForeignKey(Viajem, related_name="pessoalviajem_set", on_delete=models.CASCADE, null=True,blank=True)
    pessoal_viajem = models.ForeignKey(Funsionariu, on_delete=models.CASCADE, null=True,blank=True)
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="pviajemcreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="pviajemupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="pviajemdletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        #template = '{0.name}'
        return "pesoal viajem"
    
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
        verbose_name_plural='20-Dadus_Viajem_Pesoal-Viajem'