from django.utils import timezone
from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class ActiveManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(deleted_at__isnull=True)

class Divizaun(models.Model):
    divizaun = models.CharField(max_length=255, null=False, blank=False)
    sigla = models.CharField(max_length=10, null=True, blank=True)
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="divizauncreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="divizaunupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="divizaundeletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)
    
    def __str__(self):
        #template = '{0.name}'
        return self.divizaun
    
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
        verbose_name_plural='01-Dadus_Custom_Divizaun'

class Departamentu(models.Model):
    divizaun = models.ForeignKey(Divizaun, on_delete=models.CASCADE, null=True)
    departamentu = models.CharField(max_length=255, null=False, blank=False)
    sigla = models.CharField(max_length=10, null=True, blank=True)
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="departamentucreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="departamentuupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="departamentudeletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        #template = '{0.name}'
        return self.departamentu
    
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
        verbose_name_plural='02-Dadus_Custom_Departamentu'

class Pozisaun(models.Model):
    pozisaun = models.CharField(max_length=255, null=False, blank=False)
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="pozisauncreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="pozisaunupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="pozisaundeletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        #template = '{0.name}'
        return self.pozisaun
    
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
        verbose_name_plural='03-Dadus_Custom_Pozisaun'

class Funsaun(models.Model):
    pozisaun = models.ForeignKey(Pozisaun, on_delete=models.CASCADE, null=True)
    funsaun = models.CharField(max_length=255, null=False, blank=False)
    sigla = models.CharField(max_length=6, null=True, blank=True)
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="funsauncreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="funsaunupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="funsaundeletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        #template = '{0.name}'
        return self.funsaun
    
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
        verbose_name_plural='04-Dadus_Custom_Funsaun'

class Munisipiu(models.Model):
    munisipiu = models.CharField(max_length=255, null=False, blank=False, verbose_name="Munisipiu")
    sigla = models.CharField(max_length=5, null=True, blank=True)
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="munisipiucreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="munisipiuupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="munisipiudeletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        #template = '{0.name}'
        return self.munisipiu
    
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
        verbose_name_plural='05-Dadus_Custom_Munisipiu'

class Postu(models.Model):
    munisipiu = models.ForeignKey(Munisipiu, on_delete=models.CASCADE, null=True, related_name="Postu", verbose_name="Postu")
    postu = models.CharField(max_length=255, null=False, blank=False)
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="postucreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="postuupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="postudeletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        #template = '{0.name}'
        return self.postu
    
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
        verbose_name_plural='06-Dadus_Custom_Postu'

class Suku(models.Model):
    postu = models.ForeignKey(Postu, on_delete=models.CASCADE, null=True, related_name="Suku", verbose_name="Suku")
    suku = models.CharField(max_length=255, null=False, blank=False)
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="sukucreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="sukuupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="sukudeletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        #template = '{0.name}'
        return self.suku
    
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
        verbose_name_plural='07-Dadus_Custom_Suku'

class Feriadu(models.Model):
    loron = models.DateField(null=False, blank=False, verbose_name="Loron Feriadu")
    feriadu = models.CharField(max_length=255, null=False, blank=False, verbose_name="Feriadu")
    tipu = models.CharField(choices=[('Nasional','Nasional'),('Toleransia','Toleransia'),('Centro Chega','Centro Chega')], max_length=50, default='Nasional', null=False, blank=False, verbose_name="Tipu Feriadu")
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="feriaducreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="feriaduupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="feriadudeletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        #template = '{0.name}'
        return self.feriadu
    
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
        verbose_name_plural='08-Dadus_Custom_Feriadu'
