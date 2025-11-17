from django.urls import path
from .views import *

urlpatterns = [
	path('ajax/load-nivel/', load_nivel, name='ajax_load_nivel'),
	path('ajax/load-grau/', load_grau, name='ajax_load_grau'),
	path('ajax/load-salariu/', load_salariu, name='ajax_load_salariu'),
]