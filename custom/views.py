from django.shortcuts import render, redirect, get_object_or_404
from custom.utils import getlastid, hash_md5
from .models import *
from .forms import *
#from .utils import *
#from users.models import *
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from users.decorators import allowed_users
from datetime import *
from django.core.paginator import Paginator


# Divizaun
@login_required
def viewDivizaun(request):
	data = Divizaun.active_objects.all()
	context = {
		'active':"active",
		'page':"list",
		'data':data,
		'title':"Lista Divizaun",
	}

	return render(request,'divizaun.html',context)

@login_required
@allowed_users(allowed_roles=['admin'])
def addDivizaun(request):
	group = request.user.groups.all().first()
	if request.method == 'POST':
		_, newid = getlastid(Divizaun)
		hashid = hash_md5(str(newid))
		form = DivizaunForm(request.POST)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.id = newid
			instance.hashed = hashid
			instance.created_by = request.user
			instance.save()
			messages.success(request, f'Divizaun Adisiona ho Susesu.')
			return redirect('viewDivizaun')
	else:
		form = DivizaunForm()
	context = {
		"group":group,
		'page':"form",
		'form': form, 
		'title':"Lista Divizaun",
	}
	return render(request, 'divizaun.html', context)
	
@login_required
@allowed_users(allowed_roles=['admin'])
def hadiaDivizaun(request, hashid):
	group = request.user.groups.all().first()
	data = get_object_or_404(Divizaun, hashed=hashid)
	name = data.divizaun
	if request.method == 'POST':
		form = DivizaunForm(request.POST, instance=data)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.updated_by = request.user
			instance.save()
			messages.success(request, f'Divizaun {name} Altera ho Susesu.')
			return redirect('viewDivizaun')
	else:
		form = DivizaunForm(instance=data)
	context = {
		"group":group,
		'DivizaunActive':"active",
		'page':"form",
		'form': form, 
	}
	#form.is_bound
	return render(request, 'divizaun.html', context)

@login_required
@allowed_users(allowed_roles=['admin'])
def deleteDivizaun(request, hashid):
	user = request.user
	data = Divizaun.active_objects.get(hashed=hashid)
	naran = data.divizaun
	data.soft_delete(user)
	messages.warning(request, f'Divizaun {naran} Hapaga ho Susesu.')
	return redirect('viewDivizaun')
	

# Departamentu
@login_required
def viewDepartamentu(request):
	data = Departamentu.active_objects.all()
	context = {
		'active':"active",
		'page':"list",
		'data':data,
		'title':"Lista Departamentu",
	}

	return render(request,'departamentu.html',context)

@login_required
@allowed_users(allowed_roles=['admin'])
def addDepartamentu(request):
	group = request.user.groups.all().first()
	if request.method == 'POST':
		_, newid = getlastid(Departamentu)
		hashid = hash_md5(str(newid))
		form = DepartamentuForm(request.POST)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.id = newid
			instance.hashed = hashid
			instance.created_by = request.user
			instance.save()
			messages.success(request, f'Departamentu Adisiona ho Susesu.')
			return redirect('viewDepartamentu')
	else:
		form = DepartamentuForm()
	context = {
		"group":group,
		'page':"form",
		'form': form, 
		'title':"Lista Departamentu",
	}
	return render(request, 'departamentu.html', context)
	
@login_required
@allowed_users(allowed_roles=['admin'])
def hadiaDepartamentu(request, hashid):
	group = request.user.groups.all().first()
	data = get_object_or_404(Departamentu, hashed=hashid)
	name = data.departamentu
	if request.method == 'POST':
		form = DepartamentuForm(request.POST, instance=data)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.updated_by = request.user
			instance.save()
			messages.success(request, f'Departamentu {name} Altera ho Susesu.')
			return redirect('viewDepartamentu')
	else:
		form = DepartamentuForm(instance=data)
	context = {
		"group":group,
		'DivizaunActive':"active",
		'page':"form",
		'form': form, 
	}
	#form.is_bound
	return render(request, 'departamentu.html', context)

@login_required
@allowed_users(allowed_roles=['admin'])
def deleteDepartamentu(request, hashid):
	user = request.user
	data = Departamentu.active_objects.get(hashed=hashid)
	naran = data.departamentu
	data.soft_delete(user)
	messages.warning(request, f'Departamentu {naran} Hapaga ho Susesu.')
	return redirect('viewDepartamentu')
	

# Munisipiu
@login_required
def viewMunisipiu(request):
	data = Munisipiu.active_objects.all()
	context = {
		'active':"active",
		'page':"list",
		'data':data,
		'title':"Lista Munisipiu",
	}

	return render(request,'munisipiu.html',context)

@login_required
@allowed_users(allowed_roles=['admin'])
def addMunisipiu(request):
	group = request.user.groups.all().first()
	if request.method == 'POST':
		_, newid = getlastid(Munisipiu)
		hashid = hash_md5(str(newid))
		form = MunisipiuForm(request.POST)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.id = newid
			instance.hashed = hashid
			instance.created_by = request.user
			instance.save()
			messages.success(request, f'Munisipiu Adisiona ho Susesu.')
			return redirect('viewMunisipiu')
	else:
		form = MunisipiuForm()
	context = {
		"group":group,
		'page':"form",
		'form': form, 
		'title':"Lista Munisipiu",
	}
	return render(request, 'munisipiu.html', context)

@login_required
@allowed_users(allowed_roles=['admin'])
def hadiaMunisipiu(request, hashid):
	group = request.user.groups.all().first()
	data = get_object_or_404(Munisipiu, hashed=hashid)
	name = data.munisipiu
	if request.method == 'POST':
		form = MunisipiuForm(request.POST, instance=data)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.updated_by = request.user
			instance.save()
			messages.success(request, f'Munisipiu {name} Altera ho Susesu.')
			return redirect('viewMunisipiu')
	else:
		form = MunisipiuForm(instance=data)
	context = {
		"group":group,
		'DivizaunActive':"active",
		'page':"form",
		'form': form, 
	}
	#form.is_bound
	return render(request, 'munisipiu.html', context)

@login_required
@allowed_users(allowed_roles=['admin'])
def deleteMunisipiu(request, hashid):
	user = request.user
	data = Munisipiu.active_objects.get(hashed=hashid)
	naran = data.munisipiu
	data.soft_delete(user)
	messages.warning(request, f'Munisipiu {naran} Hapaga ho Susesu.')
	return redirect('viewMunisipiu')
	

# Pozisaun
@login_required
def viewPozisaun(request):
	data = Pozisaun.active_objects.all()
	context = {
		'active':"active",
		'page':"list",
		'data':data,
		'title':"Lista Pozisaun",
	}

	return render(request,'pozisaun.html',context)

@login_required
@allowed_users(allowed_roles=['admin'])
def addPozisaun(request):
	group = request.user.groups.all().first()
	if request.method == 'POST':
		_, newid = getlastid(Pozisaun)
		hashid = hash_md5(str(newid))
		form = PozisaunForm(request.POST)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.id = newid
			instance.hashed = hashid
			instance.created_by = request.user
			instance.save()
			messages.success(request, f'Pozisaun Adisiona ho Susesu.')
			return redirect('viewPozisaun')
	else:
		form = PozisaunForm()
	context = {
		"group":group,
		'page':"form",
		'form': form, 
		'title':"Lista Pozisaun",
	}
	return render(request, 'pozisaun.html', context)

@login_required
@allowed_users(allowed_roles=['admin'])
def hadiaPozisaun(request, hashid):
	group = request.user.groups.all().first()
	data = get_object_or_404(Pozisaun, hashed=hashid)
	name = data.pozisaun
	if request.method == 'POST':
		form = PozisaunForm(request.POST, instance=data)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.updated_by = request.user
			instance.save()
			messages.success(request, f'Pozisaun {name} Altera ho Susesu.')
			return redirect('viewPozisaun')
	else:
		form = PozisaunForm(instance=data)
	context = {
		"group":group,
		'PozisaunnActive':"active",
		'page':"form",
		'form': form, 
	}
	#form.is_bound
	return render(request, 'pozisaun.html', context)

@login_required
@allowed_users(allowed_roles=['admin'])
def deletePozisaun(request, hashid):
	user = request.user
	data = Pozisaun.active_objects.get(hashed=hashid)
	naran = data.pozisaun
	data.soft_delete(user)
	messages.warning(request, f'Pozisaun {naran} Hapaga ho Susesu.')
	return redirect('viewPozisaun')
	

# Funsaun
@login_required
def viewFunsaun(request):
	data = Funsaun.active_objects.all()
	context = {
		'active':"active",
		'page':"list",
		'data':data,
		'title':"Lista Funsaun",
	}

	return render(request,'funsaun.html',context)

@login_required
@allowed_users(allowed_roles=['admin'])
def addFunsaun(request):
	group = request.user.groups.all().first()
	if request.method == 'POST':
		_, newid = getlastid(Funsaun)
		hashid = hash_md5(str(newid))
		form = FunsaunForm(request.POST)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.id = newid
			instance.hashed = hashid
			instance.created_by = request.user
			instance.save()
			messages.success(request, f'Funsaun Adisiona ho Susesu.')
			return redirect('viewFunsaun')
	else:
		form = FunsaunForm()
	context = {
		"group":group,
		'page':"form",
		'form': form, 
		'title':"Lista Funsaun",
	}
	return render(request, 'funsaun.html', context)

@login_required
@allowed_users(allowed_roles=['admin'])
def hadiaFunsaun(request, hashid):
	group = request.user.groups.all().first()
	data = get_object_or_404(Funsaun, hashed=hashid)
	name = data.funsaun
	if request.method == 'POST':
		form = FunsaunForm(request.POST, instance=data)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.updated_by = request.user
			instance.save()
			messages.success(request, f'Funsaun {name} Altera ho Susesu.')
			return redirect('viewFunsaun')
	else:
		form = FunsaunForm(instance=data)
	context = {
		"group":group,
		'FunsaunActive':"active",
		'page':"form",
		'form': form, 
	}
	#form.is_bound
	return render(request, 'funsaun.html', context)

@login_required
@allowed_users(allowed_roles=['admin'])
def deleteFunsaun(request, hashid):
	user = request.user
	data = Funsaun.active_objects.get(hashed=hashid)
	naran = data.funsaun
	data.soft_delete(user)
	messages.warning(request, f'Funsaun {naran} Hapaga ho Susesu.')
	return redirect('viewFunsaun')
	

# Postu
@login_required
def viewPostu(request):
	data = Postu.active_objects.all()
	context = {
		'active':"active",
		'page':"list",
		'data':data,
		'title':"Lista Postu",
	}

	return render(request,'postu.html',context)

@login_required
@allowed_users(allowed_roles=['admin'])
def addPostu(request):
	group = request.user.groups.all().first()
	if request.method == 'POST':
		_, newid = getlastid(Postu)
		hashid = hash_md5(str(newid))
		form = PostuForm(request.POST)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.id = newid
			instance.hashed = hashid
			instance.created_by = request.user
			instance.save()
			messages.success(request, f'Postu Adisiona ho Susesu.')
			return redirect('viewPostu')
	else:
		form = PostuForm()
	context = {
		"group":group,
		'page':"form",
		'form': form, 
		'title':"Lista Postu",
	}
	return render(request, 'postu.html', context)
@login_required
@allowed_users(allowed_roles=['admin'])
def hadiaPostu(request, hashid):
	group = request.user.groups.all().first()
	data = get_object_or_404(Postu, hashed=hashid)
	name = data.postu
	if request.method == 'POST':
		form = PostuForm(request.POST, instance=data)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.updated_by = request.user
			instance.save()
			messages.success(request, f'Postu {name} Altera ho Susesu.')
			return redirect('viewPostu')
	else:
		form = PostuForm(instance=data)
	context = {
		"group":group,
		'MunisipiuActive':"active",
		'page':"form",
		'form': form, 
	}
	#form.is_bound
	return render(request, 'postu.html', context)

@login_required
@allowed_users(allowed_roles=['admin'])
def deletePostu(request, hashid):
	user = request.user
	data = Postu.active_objects.get(hashed=hashid)
	naran = data.postu
	data.soft_delete(user)
	messages.warning(request, f'Postu {naran} Apaga ho Susesu.')
	return redirect('viewPostu')
	

# Suku
@login_required
def viewSuku(request):
	data = Suku.active_objects.all()
	paginator = Paginator(data, 10)
	page_number = request.GET.get('page')
	page_obj = paginator.get_page(page_number)
	context = {
		'active':"active",
		'page':"list",
		'data':data,
		'page_obj': page_obj,
		'paginator': paginator,
		'title':"Lista Suku",
	}

	return render(request,'suku.html',context)

@login_required
@allowed_users(allowed_roles=['admin'])
def addSuku(request):
	group = request.user.groups.all().first()
	if request.method == 'POST':
		_, newid = getlastid(Suku)
		hashid = hash_md5(str(newid))
		form = SukuForm(request.POST)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.id = newid
			instance.hashed = hashid
			instance.created_by = request.user
			instance.save()
			messages.success(request, f'Suku Adisiona ho Susesu.')
			return redirect('viewSuku')
	else:
		form = SukuForm()
	context = {
		"group":group,
		'page':"form",
		'form': form, 
		'title':"Lista Suku",
	}
	return render(request, 'suku.html', context)

@login_required
@allowed_users(allowed_roles=['admin'])
def hadiaSuku(request, hashid):
	group = request.user.groups.all().first()
	data = get_object_or_404(Suku, hashed=hashid)
	name = data.suku
	if request.method == 'POST':
		form = SukuForm(request.POST, instance=data)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.updated_by = request.user
			instance.save()
			messages.success(request, f'Suku {name} Altera ho Susesu.')
			return redirect('viewSuku')
	else:
		form = SukuForm(instance=data)
	context = {
		"group":group,
		'MunisipiuActive':"active",
		'page':"form",
		'form': form, 
	}
	#form.is_bound
	return render(request, 'suku.html', context)
	
@login_required
@allowed_users(allowed_roles=['admin'])
def deleteSuku(request, hashid):
	user = request.user
	data = Suku.active_objects.get(hashed=hashid)
	naran = data.suku
	data.soft_delete()
	messages.warning(request, f'Suku {naran} Apaga ho Susesu.')
	return redirect('viewSuku')


# Feriadu
@login_required
def viewFeriadu(request):
	year = datetime.today().year
	data = Feriadu.active_objects.filter(loron__year=year).order_by('loron')
	context = {
		'active':"active",
		'page':"list",
		'data':data,
		'title':"Lista Feriadu",
	}

	return render(request,'feriadu.html',context)

@login_required
@allowed_users(allowed_roles=['admin'])
def addFeriadu(request):
	group = request.user.groups.all().first()
	if request.method == 'POST':
		_, newid = getlastid(Feriadu)
		hashid = hash_md5(str(newid))
		form = FeriaduForm(request.POST)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.id = newid
			instance.hashed = hashid
			instance.created_by = request.user
			instance.save()
			messages.success(request, f'Feriadu Adisiona ho Susesu.')
			return redirect('viewFeriadu')
	else:
		form = FeriaduForm()
	context = {
		"group":group,
		'page':"form",
		'form': form, 
		'title':"Lista Feriadu",
	}
	return render(request, 'feriadu.html', context)
	
@login_required
@allowed_users(allowed_roles=['admin'])
def hadiaFeriadu(request, hashid):
	group = request.user.groups.all().first()
	data = get_object_or_404(Feriadu, hashed=hashid)
	name = data.feriadu
	if request.method == 'POST':
		form = FeriaduForm(request.POST, instance=data)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.updated_by = request.user
			instance.save()
			messages.success(request, f'Feriadu {name} Altera ho Susesu.')
			return redirect('viewFeriadu')
	else:
		form = FeriaduForm(instance=data)
	context = {
		"group":group,
		'FeriaduActive':"active",
		'page':"form",
		'form': form, 
	}
	#form.is_bound
	return render(request, 'feriadu.html', context)

@login_required
@allowed_users(allowed_roles=['admin'])
def deleteFeriadu(request, hashid):
	user = request.user
	data = Feriadu.active_objects.get(hashed=hashid)
	naran = data.feriadu
	data.hard_delete()
	messages.warning(request, f'Feriadu {naran} Hapaga ho Susesu.')
	return redirect('viewFeriadu')


@login_required
def load_posts(request):
	mun_id = request.GET.get('munisipiu')
	posts = Postu.active_objects.filter(munisipiu_id=mun_id).order_by('postu')
	return render(request, 'posts_dropdown.html', {'postu': posts})

@login_required
def load_villages(request):
	post_id = request.GET.get('postu')
	villages = Suku.active_objects.filter(postu_id=post_id).order_by('suku')
	return render(request, 'villages_dropdown.html', {'suku': villages})

@login_required
def load_departamentu(request):
	divizaun_id = request.GET.get('divizaun')
	departamentu = Departamentu.active_objects.filter(divizaun_id=divizaun_id).order_by('departamentu')
	return render(request, 'departamentu_dropdown.html', {'departamentu': departamentu})

@login_required
def load_funsaun(request):
	pozisaun_id = request.GET.get('pozisaun')
	funsaun = Funsaun.active_objects.filter(pozisaun_id=pozisaun_id).order_by('funsaun')
	return render(request, 'funsaun_dropdown.html', {'funsaun': funsaun})
