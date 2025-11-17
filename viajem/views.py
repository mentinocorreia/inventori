from django.shortcuts import render, redirect, get_object_or_404
from funsionariu.models import FatinSerbisu
from custom.models import Funsaun, Pozisaun
from .models import *
from .forms import *
#from .utils import *
#from users.models import *
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from users.decorators import allowed_users
from datetime import *
from datetime import *
from django.core.paginator import Paginator
from custom.utils import getlastid, hash_md5

# Create your views here.

# Lista Viajem
@login_required
def viewViajem(request):
	data = Viajem.active_objects.all().order_by('-loron_remata')
	paginator = Paginator(data, 50)
	page_number = request.GET.get('page')
	page_obj = paginator.get_page(page_number)
	context = {
		'active':"active",
		'page':"list",
		'data':data,
		'paginator': paginator,
		'page_obj': page_obj,
		'title':"Lista Viajem",
	}

	return render(request,'viajem.html',context)

# Lista Pessoa Viajem
@login_required
@allowed_users(allowed_roles=['admin'])
def viewPViajem(request):
	today = datetime.now().date()
	data = PessoalViajem.active_objects.filter(viajem__loron_remata__gte=today).order_by('-viajem__loron_hahu')
	paginator = Paginator(data, 50)
	page_number = request.GET.get('page')
	page_obj = paginator.get_page(page_number)
	context = {
		'active':"active",
		'page':"pesoa list",
		'data':data,
		'paginator': paginator,
		'page_obj': page_obj,
		'title':"Lista Pesoa Viajem",
	}

	return render(request,'viajem.html',context)

#Hare'e Viajem ba Viajem ida
@allowed_users(allowed_roles=['admin'])
def detailViajem(request, hashid):
	viajem = Viajem.active_objects.get(hashed=hashid)
	context = {
		"title": f"Viajem",
		"page": "detail",
		"viajem": viajem,
	}
	return render(request, 'viajem.html', context)

#Aumenta Viajem ida
@login_required
@allowed_users(allowed_roles=['admin'])
def addViajem(request):
	group = request.user.groups.all().first()
	if request.method == 'POST':
		_, newid = getlastid(Viajem)
		hashid = hash_md5(str(newid))
		form = ViajemForm(request.POST)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.id = newid
			instance.hashed = hashid
			instance.created_by = request.user

			loron_ba = instance.loron_hahu
			loron_fila = instance.loron_remata
			total = 0
			total = float((loron_fila - loron_ba).days)

			if (total == 0):
				instance.total = 0.5
				messages.success(request, f'Viajem Adisiona ho Susesu.')
				instance.save()
			elif (total >0):
				instance.total = total
				instance.save()
				messages.success(request, f'Viajem Adisiona ho Susesu.')
			else:
				messages.success(request, f'Faila adisiona Viajem.')
			return redirect('detailViajem', hashid)
	else:
		form = ViajemForm()
	context = {
		"group":group,
		'page':"form",
		'form': form, 
		'title':"Lista Viajem",
	}
	return render(request, 'viajem.html', context)

#Hadia Viajem ida
@login_required
@allowed_users(allowed_roles=['admin'])
def hadiaViajem(request, hashid):
	group = request.user.groups.all().first()
	data = get_object_or_404(Viajem, hashed=hashid)
	name = data.viajem
	if request.method == 'POST':
		form = ViajemForm(request.POST, instance=data)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.updated_by = request.user

			loron_ba = instance.loron_hahu
			loron_fila = instance.loron_remata
			total = 0
			total = float((loron_fila - loron_ba).days)

			if (total == 0):
				instance.total = 0.5
				messages.success(request, f'Viajem Adisiona ho Susesu.')
				instance.save()
			elif (total >0):
				instance.total = total
				instance.save()
				messages.success(request, f'Viajem Adisiona ho Susesu.')
			else:
				messages.success(request, f'Faila adisiona Viajem.')
			return redirect('detailViajem', hashid)
			return redirect('viewViajem')
	else:
		form = ViajemForm(instance=data)
	context = {
		"group":group,
		'ViajemActive':"active",
		'page':"form",
		'form': form, 
	}
	#form.is_bound
	return render(request, 'viajem.html', context)

#Hamos Viajem ida
@login_required
@allowed_users(allowed_roles=['admin'])
def deleteViajem(request, hashid):
	user = request.user
	data = Viajem.objects.get(hashed=hashid)
	naran = data.Viajem
	data.soft_delete(user)
	messages.warning(request, f'Viajem {naran} Hapaga ho Susesu.')
	return redirect('viewViajem')

#Rejistu Rute
@login_required
@allowed_users(allowed_roles=['admin'])
def addRute(request, hashidviajem):
	group = request.user.groups.all().first()
	viajemData = Viajem.active_objects.get(hashed=hashidviajem)
	if request.method == 'POST':
		_, newid = getlastid(Rute)
		hashid = hash_md5(str(newid))
		user = request.user
		fatin_orijem = request.POST.get('fatin_orijem')
		fatin_destinasaun = request.POST.get('fatin_destinasaun')
		loron_viajem = request.POST.get('loron_viajem')
		objetivu = request.POST.get('objetivu')
		
		rute = Rute.objects.create(id=newid,hashed=hashid,created_by=user,viajem=viajemData,fatin_orijem_id=fatin_orijem,fatin_destinasaun_id=fatin_destinasaun,loron_viajem=loron_viajem,objetivu=objetivu)

		messages.success(request, f'Rute rejistu ho Susesu.')
		return redirect('detailViajem', hashidviajem)
	else:
		form = RuteForm()
	context = {
		"group":group,
		'page':"form",
		'form': form, 
		'title':"Rejistu Transporte",
	}
	return render(request, 'viajem.html', context)

#Hadia Rute ida
@login_required
@allowed_users(allowed_roles=['admin'])
def hadiaRute(request, hashidviajem, hashidrute):
	group = request.user.groups.all().first()
	data = get_object_or_404(Rute, hashed=hashidrute)
	name = data.objetivu
	if request.method == 'POST':
		form = RuteForm(request.POST, instance=data)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.updated_by = request.user
			instance.save()
			messages.success(request, f'Rute Altera ho Susesu.')
			return redirect('detailViajem', hashidviajem)
	else:
		form =RuteForm(instance=data)
	context = {
		"group":group,
		'ViajemActive':"active",
		'page':"form",
		'form': form, 
	}
	#form.is_bound
	return render(request, 'viajem.html', context)

#Hamos Rute ida
@login_required
@allowed_users(allowed_roles=['admin'])
def deleteRute(request, hashidviajem, hashidrute):
	user = request.user
	data = Rute.objects.get(hashed=hashidrute)
	naran = data.objetivu
	data.delete()
	messages.warning(request, f'Rute Hamos ho Susesu.')
	return redirect('detailViajem', hashidviajem)

#Rejistu Pesoal Viajem
@login_required
@allowed_users(allowed_roles=['admin'])
def addPesoalViajem(request, hashidviajem):
	group = request.user.groups.all().first()
	viajemData = Viajem.active_objects.get(hashed=hashidviajem)
	if request.method == 'POST':
		_, newid = getlastid(PessoalViajem)
		hashid = hash_md5(str(newid))
		user = request.user
		pessoal_viajem = request.POST.get('pessoal_viajem')
		
		pessoal_viajem = PessoalViajem.objects.create(id=newid,hashed=hashid,created_by=user,viajem=viajemData,pessoal_viajem_id=pessoal_viajem)

		messages.success(request, f'Pesoal Viajem rejistu ho Susesu.')
		return redirect('detailViajem', hashidviajem)
	else:
		form = PessoalViajemForm()
	context = {
		"group":group,
		'page':"form",
		'form': form, 
		'title':"Rejistu Pesoal Viajem",
	}
	return render(request, 'viajem.html', context)

#Hadia Pesoal Viajem ida
@login_required
@allowed_users(allowed_roles=['admin'])
def hadiaPesoalViajem(request, hashidviajem, hashidpviajem):
	group = request.user.groups.all().first()
	data = get_object_or_404(PessoalViajem, hashed=hashidpviajem)
	name = data.pessoal_viajem
	if request.method == 'POST':
		form = PessoalViajemForm(request.POST, instance=data)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.updated_by = request.user
			instance.save()
			messages.success(request, f'Pesoal Viajem Altera ho Susesu.')
			return redirect('detailViajem', hashidviajem)
	else:
		form =PessoalViajemForm(instance=data)
	context = {
		"group":group,
		'ViajemActive':"active",
		'page':"form",
		'form': form, 
	}
	#form.is_bound
	return render(request, 'viajem.html', context)

#Hamos Pesoa Viajem ida
@login_required
@allowed_users(allowed_roles=['admin'])
def deletePesoalViajem(request, hashidviajem, hashidpviajem):
	user = request.user
	data = PessoalViajem.objects.get(hashed=hashidpviajem)
	data.delete()
	messages.warning(request, f'Pesoal Viajem Hamos ho Susesu.')
	return redirect('detailViajem', hashidviajem)

#Imprimi MoP
@allowed_users(allowed_roles=['admin'])
def imprimiMoP(request, hashidviajem, hashidpviajem):

	total = 0

	viajemData = Viajem.active_objects.get(hashed=hashidviajem)

	ruteData = Rute.active_objects.filter(viajem=viajemData)

	pessoalViajem = PessoalViajem.active_objects.get(hashed=hashidpviajem)
	
	fSerbisu = FatinSerbisu.active_objects.get(status_kontratu=1,funsionariu=pessoalViajem.pessoal_viajem.id)

	data1 = FatinSerbisu.objects.get(funsionariu=pessoalViajem.pessoal_viajem.id, status_kontratu__in=[1, 2, 3, 4, 5])

	#Count day between loron_remata and loron_hahu
	dif = viajemData.loron_remata - viajemData.loron_hahu
	total_loron = dif.days
	if total_loron < 1:
		total_loron = 0.5

	if fSerbisu.hierarkia.hierarkia == "Ofisial":
		if total_loron >= 1:
			total = total_loron * 40
		else:
			total = 20
	elif fSerbisu.hierarkia.hierarkia == "Estrutural":
		if fSerbisu.nivel.nivel == "Konsellu Administrasaun":
			if total_loron >= 1:
				total = total_loron * 80
			else:
				total = 40
		else:
			if total_loron >= 1:
				total = total_loron * 60
			else:
				total = 30

	context = {
		"title": f"Viajem",
		"page": "detail",
		"atividadeData": viajemData,
		"viajemData": viajemData,
		"fSerbisu": fSerbisu,
		"ruteData": ruteData,
		"pessoalViajem": pessoalViajem,

		"total_loron": total_loron,
		"total": total,
	}
	return render(request, 'printMoP.html', context)
