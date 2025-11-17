from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from users.decorators import allowed_users
from .models import *

# Create your views here.

@login_required
def load_grau(request):
	hierarkia_id = request.GET.get('hierarkia')
	grau = Grau.active_objects.filter(hierarkia_id=hierarkia_id).order_by('grau')
	return render(request, 'grau_dropdown.html', {'grau': grau})

@login_required
def load_nivel(request):
	grau_id = request.GET.get('grau')
	nivel = Nivel.active_objects.filter(grau_id=grau_id).order_by('nivel')
	return render(request, 'nivel_dropdown.html', {'nivel': nivel})

@login_required
def load_salariu(request):
	nivel_id = request.GET.get('nivel')
	salariu = Salariu.active_objects.filter(nivel_id=nivel_id).order_by('nivel_id')
	return render(request, 'salariu_dropdown.html', {'salariu': salariu})