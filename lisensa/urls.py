from django.urls import path
from lisensa.views import *

urlpatterns = [

    #Funsionariu
    path('lista-funsionariu_lisensa/', viewLisensaFunsionariu, name='viewLisensaFunsionariu'),
]