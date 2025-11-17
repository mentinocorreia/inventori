from django.urls import path
from .views import *

urlpatterns = [

    #Divizaun
    path('lista-divizaun/', viewDivizaun, name='viewDivizaun'),
    path('aumenta-divizaun/', addDivizaun, name='addDivizaun'),
    path('hadia-divizaun/<str:hashid>/', hadiaDivizaun, name='hadiaDivizaun'),
    path('hamos-divizaun/<str:hashid>/', deleteDivizaun, name='deleteDivizaun'),

    #Departamentu
    path('lista-departamentu/', viewDepartamentu, name='viewDepartamentu'),
    path('aumenta-departamentu/', addDepartamentu, name='addDepartamentu'),
    path('hadia-departamentu/<str:hashid>/', hadiaDepartamentu, name='hadiaDepartamentu'),
    path('hamos-departamentu/<str:hashid>/', deleteDepartamentu, name='deleteDepartamentu'),

    #Pozisaun
    path('lista-pozisaun/', viewPozisaun, name='viewPozisaun'),
    path('aumenta-pozisaun/', addPozisaun, name='addPozisaun'),
    path('hadia-pozisaun/<str:hashid>/', hadiaPozisaun, name='hadiaPozisaun'),
    path('hamos-pozisaun/<str:hashid>/', deletePozisaun, name='deletePozisaun'),

    #Funsaun
    path('lista-funsaun/', viewFunsaun, name='viewFunsaun'),
    path('aumenta-funsaun/', addFunsaun, name='addFunsaun'),
    path('hadia-funsaun/<str:hashid>/', hadiaFunsaun, name='hadiaFunsaun'),
    path('hamos-funsaun/<str:hashid>/', deleteFunsaun, name='deleteFunsaun'),

    #Munisipiu
    path('lista-munisipiu/', viewMunisipiu, name='viewMunisipiu'),
    path('aumenta-munisipiu/', addMunisipiu, name='addMunisipiu'),
    path('hadia-munisipiu/<str:hashid>/', hadiaMunisipiu, name='hadiaMunisipiu'),
    path('hamos-munisipiu/<str:hashid>/', deleteMunisipiu, name='deleteMunisipiu'),

    #Postu
    path('lista-postu/', viewPostu, name='viewPostu'),
    path('aumenta-postu/', addPostu, name='addPostu'),
    path('hadia-postu/<str:hashid>/', hadiaPostu, name='hadiaPostu'),
    path('hamos-postu/<str:hashid>/', deletePostu, name='deletePostu'),

    #Suku
    path('lista-suku/', viewSuku, name='viewSuku'),
    path('aumenta-suku/', addSuku, name='addSuku'),
    path('hadia-suku/<str:hashid>/', hadiaSuku, name='hadiaSuku'),
    path('hamos-suku/<str:hashid>/', deleteSuku, name='deleteSuku'),

    #Feriadu
    path('lista-feriadu/', viewFeriadu, name='viewFeriadu'),
    path('aumenta-feriadu/', addFeriadu, name='addFeriadu'),
    path('hadia-feriadu/<str:hashid>/', hadiaFeriadu, name='hadiaFeriadu'),
    path('hamos-feriadu/<str:hashid>/', deleteFeriadu, name='deleteFeriadu'),
    

	path('ajax/load-posts/', load_posts, name='ajax_load_posts'),
	path('ajax/load-villages/', load_villages, name='ajax_load_villages'),
    
	path('ajax/load-departamentu/', load_departamentu, name='ajax_load_departamentu'),
    
	path('ajax/load-funsaun/', load_funsaun, name='ajax_load_funsaun'),
]