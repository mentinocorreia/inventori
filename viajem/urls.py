from django.urls import path
from viajem.views import *

urlpatterns = [

    #Funsionariu
    path('lista-viajem/', viewViajem, name='viewViajem'),
    path('lista-pessoa_viajem/', viewPViajem, name='viewPViajem'),
    path('aumenta-viajem/', addViajem, name='addViajem'),
    path('detallu-viajem/<str:hashid>/', detailViajem, name='detailViajem'),
    path('hadia-viajem/<str:hashid>/', hadiaViajem, name='hadiaViajem'),
    path('hamos-viajem/<str:hashid>/', deleteViajem, name='deleteViajem'),
    path('rejistu-rute/<str:hashidviajem>/', addRute, name='addRute'),
    path('hadia-rute/<str:hashidviajem>/<str:hashidrute>/', hadiaRute, name='hadiaRute'),
    path('hamos-rute/<str:hashidviajem>/<str:hashidrute>/', deleteRute, name='hamosRute'),
    path('rejistu-pesoal_viajem/<str:hashidviajem>/', addPesoalViajem, name='addPesoalViajem'),
    path('hadia-pesoal_viajem/<str:hashidviajem>/<str:hashidpviajem>/', hadiaPesoalViajem, name='hadiaPesoalViajem'),
    path('hamos-pesoal_viajem/<str:hashidviajem>/<str:hashidpviajem>/', deletePesoalViajem, name='hamosPesoalViajem'),
    path('imprimi-MoP/<str:hashidviajem>/<str:hashidpviajem>/', imprimiMoP, name='imprimi'),
]