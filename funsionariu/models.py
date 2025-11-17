from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from custom.models import Divizaun, Departamentu, Pozisaun, Funsaun, Munisipiu, Postu, Suku
from salariu.models import *

# Create your models here.

class ActiveManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(deleted_at__isnull=True)

class Funsionariu(models.Model):
    nu_identifikasaun = models.CharField(max_length=17, null=False, blank=False,verbose_name="Nu BI/Eleitoral/Pasaporte")
    nu_funsionariu = models.CharField(max_length=8, null=False, blank=False, default=0,verbose_name="Nu ID Card")
    naran = models.CharField(max_length=30, null=False, blank=False,verbose_name="Naran Uluk")
    apelidu = models.CharField(max_length=100, null=True, blank=True,verbose_name="Naran Rohan (Apelidu)")
    sexu = models.CharField(choices=[('Mane','Mane'),('Feto','Feto')],max_length=10,null=True,verbose_name="Seksu")
    estadu_sivil = models.CharField(choices=[('Kazadu/a','Kazadu/a'),('Klosan','Klosan'),('Barlakeadu/a','Barlakeadu/a'),('Viuvu/a','Viuvu/a')],max_length=30,null=True,verbose_name="Estadu Sivil")
    data_moris = models.DateField(null=True,blank=True,verbose_name="Loron Moris")
    fatin_moris = models.CharField(max_length=100, null=True, blank=True,verbose_name="Fatin Moris")
    munisipiu = models.ForeignKey(Munisipiu, on_delete=models.CASCADE, null=True,related_name="Munisipiu",blank=True)
    postu = models.ForeignKey(Postu, on_delete=models.CASCADE, null=True,related_name="Postu",blank=True)
    suku = models.ForeignKey(Suku, on_delete=models.CASCADE, null=True,related_name="Suku",blank=True)
    aldeia = models.CharField(max_length=100, null=True, blank=True,verbose_name="Aldeia")
    hela_fatin = models.CharField(max_length=100, null=True, blank=True,verbose_name="Hela Fatin")
    tipu_ran = models.CharField(choices=[('A','A'),('A+','A+'),('A-','A-'),('B','B'),('B+','B+'),('B-','B-'),('AB','AB'),('AB+','AB+'),('AB-','AB-'),('O','O')], max_length=3, null=True, blank=True, verbose_name="Tipu Ran")
    altura = models.CharField(max_length=3, null=True, blank=True,verbose_name="Altura")
    nivel_estudu = models.CharField(choices=[('La iha','La iha'),('Ensinu Baziku','Ensinu Baziku'),('Ensinu Sekundariu','Ensinu Sekundariu'),('Lisensiatura','Lisensiatura'),('Masteradu','Masteradu'),('Doutoramentu','Doutoramentu')], max_length=100, null=True, blank=True, verbose_name="Nivel Edukasaun")
    area_estudu = models.CharField(max_length=100, null=True, blank=True, verbose_name="Area Espesialidade")
    instituisaun = models.CharField(max_length=100, null=True, blank=True, verbose_name="Instituisaun")
    status_estudu = models.CharField(choices=[('Remata','Remata'),('Kontinua','Kontinua'),('La Remata','La Remata')], max_length=50, null=True, blank=True, verbose_name="Status")
    tinan_estudu = models.CharField(max_length=4, null=True, blank=True, verbose_name="Tinan Gradua")
    kontaktu = models.CharField(max_length=8, null=True, blank=True,verbose_name="Numeru Telemovel")
    email_pessoal = models.EmailField(max_length=254,verbose_name="Email Pessoal")
    email_ofisial = models.EmailField(max_length=254,verbose_name="Email Ofisial")
    anexu = models.FileField(upload_to='Funsionariu/Dokumentus', null=True,blank=True,verbose_name="Anexu Dokumentus")
    imajen = models.ImageField(upload_to='Funsionariu/Profile', null=True,blank=True,verbose_name="Fotografia")
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="funsionariucreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="funsionariuupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="funsionariudeletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)
    
    def __str__(self):
        #template = '{0.name}'
        nk = self.naran + " " + self.apelidu
        return nk
    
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
        verbose_name_plural='13-Dadus_Funsionariu_funsionariu'

class FatinSerbisu(models.Model):
    funsionariu = models.ForeignKey(Funsionariu, on_delete=models.CASCADE, related_name="funsionariuKSerbisu", verbose_name="Funsionariu")
    pozisaun = models.ForeignKey(Pozisaun, on_delete=models.CASCADE, null=True,related_name="Pozisaun",blank=True)
    funsaun = models.ForeignKey(Funsaun, on_delete=models.CASCADE, null=True, related_name="Funsaun", blank=True)
    hierarkia = models.ForeignKey(Hierarkia, on_delete=models.CASCADE, null=True)
    grau = models.ForeignKey(Grau, on_delete=models.CASCADE, null=True)
    nivel = models.ForeignKey(Nivel, on_delete=models.CASCADE, null=True)
    salariu = models.ForeignKey(Salariu, on_delete=models.CASCADE, null=True)
    fundus = models.CharField(choices=[('OGE','OGE'),('Doador','Doador')],default="OGE",max_length=10,null=True,verbose_name="Fundus")
    salariu1 = models.DecimalField(default=0, max_digits=7, decimal_places=2, null=True, blank=True, verbose_name="Salariu Negosiasaun")
    kontratu_inisiu = models.DateField(null=True,blank=True,verbose_name="Hahu Kontratu")
    kontratu_remata = models.DateField(null=True,blank=True,default="",verbose_name="Kontratu Remata")
    divizaun = models.ForeignKey(Divizaun, on_delete=models.CASCADE, null=True,related_name="Divizaun",blank=True)
    departamentu = models.ForeignKey(Departamentu, on_delete=models.CASCADE, null=True,verbose_name="Departamentu",blank=True)
    tipu_kontratu = models.CharField(choices=[('0','Permanente'),('1','Ajente'),('2','Kazual')],default=2,max_length=25,null=True,verbose_name="Tipu Kontratu")
    status_kontratu = models.CharField(choices=[('0','Dez Ativu'),('1','Ativu'),('2','Rejigna-an'),('3','Kontratu Remata'), ('4','Falta Orsamentu'), ('5','Demite')], default="1", max_length=1, null=True, blank=True, verbose_name="Estatus_Kontratu")
    isFoun = models.BooleanField(default=True)
    file = models.FileField(upload_to='Kontratu', null=True,blank=True,verbose_name="Anexu Kontratu")
    obs_kontratu = models.TextField(max_length=255, null=True, blank=True,verbose_name="Observasaun")

    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="fserbisucreatedbys")
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="fserbisuupdatetedbys")
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    deleted_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name="fserbisudeletedbys")
    deleted_at = models.DateTimeField(null=True, blank=True)
    hashed = models.CharField(max_length=32, null=True, blank=True)

    def __str__(self):
        template = '{0.funsionariu}'
        return template.format(self)
    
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
        verbose_name_plural='14-Dadus_Funsionariu_fatin-Serbisu'
