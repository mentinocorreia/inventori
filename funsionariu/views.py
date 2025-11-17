from django.shortcuts import render, redirect, get_object_or_404
from django.core.exceptions import ObjectDoesNotExist
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from users.decorators import allowed_users
from datetime import *
from django.core.paginator import Paginator

from viajem.models import PessoalViajem
from .models import *
from custom.models import Feriadu
from lisensa.models import *
from lisensa.forms import *
from .forms import *
from custom.utils import getlastid, hash_md5,getjustnewid
from users.models import *

from rest_framework import generics
from .serializers import FunsionariuSerializer, DivizaunSerializer


#Hare'e Funsionariu hotu
@login_required
@allowed_users(allowed_roles=['admin'])
def viewFunsionariu(request):
	data = Funsionariu.active_objects.all().order_by('nu_funsionariu')
	
	paginator = Paginator(data, 100)
	page_number = request.GET.get('page')
	page_obj = paginator.get_page(page_number)
	context = {
		'active':"active",
		'page':"list",
		'data':data,
		'paginator': paginator,
		'page_obj': page_obj,
		'title':"Lista Funsionariu",
	}

	return render(request,'funsionariu.html',context)

#Hare'e Funsionariu Determinadu
@login_required
@allowed_users(allowed_roles=['admin'])
def viewFunsionariuKontratu(request):
	data = FatinSerbisu.objects.filter(status_kontratu=1)
	paginator = Paginator(data, 100)
	page_number = request.GET.get('page')
	page_obj = paginator.get_page(page_number)
	context = {
		'active':"active",
		'page':"list-kontratu",
		'data':data,
		'paginator': paginator,
		'page_obj': page_obj,
		'title':"Lista Funsionariu",
	}

	return render(request,'funsionariu.html',context)

#Hare'e Funsionariu hotu
@login_required
@allowed_users(allowed_roles=['chega_user_pmis'])
def viewFunsionariuIda(request):
	data = Funsionariu.active_objects.get(nu_funsionariu=request.user.username)
	
	return redirect('detailFunsionariu', data.hashed)

#Hare'e detallu informasaun Funsionariu Ida
@login_required
@allowed_users(allowed_roles=['admin'])
def detailFunsionariu(request,hashid):
	group = request.user.groups.all().all()
	data = get_object_or_404(Funsionariu,hashed=hashid)
	data1 = FatinSerbisu.objects.get(funsionariu=data, status_kontratu__in=[1, 2, 3, 4, 5])
	data2 = FatinSerbisu.objects.filter(funsionariu=data, status_kontratu=0)
	konta_istoria_kontratu = FatinSerbisu.objects.filter(funsionariu=data).count()

	#Inisia Variable Data ho Tinan
	today = datetime.now().date()
	year = datetime.today().year
	month = datetime.today().month
	cuti = 0.0
	totalloron = 0.0
	faltaloron = 0.0

	annual = 0.0
	moras = 0.0
	maternidade = 0.0
	paternidade = 0.0
	kazamentu = 0.0
	lutu = 0.0
	adat = 0.0
	mediku = 0.0
	annual1 = 20.0
	moras1 = 12.0
	maternidade1 = 65.0
	paternidade1 = 5.0
	kazamentu1 = 1.0
	lutu1 = 1.0
	adat1 = 1.0
	mediku1 = 1.0
	
	try:
		data3 = Lisensa.objects.get(funsionariu=data, status=1)
		date1 = data3.loron_hahu
		date2 = data3.loron_hakotu

		#Kondisaun ba lisensa mak ativu hela
		if today <= date2:
			#Fo Kondisaun ba Lisensa | and today <= date2
			if today >= date1:
				es = "Lisensa Ativu"

			elif today < date1:
				es = "Planu Lisensa"

			#Konta Total Cuti
			dif = date2 - date1

			for i in range(dif.days + 1):
				day = date1 + timedelta(days=i)
				if day.weekday() < 5 and not Feriadu.objects.filter(loron=day, loron__year=year).exists(): # 5 represents Saturday, 6 represents Sunday
					cuti += 1

			if data3.half_hahu == True and not Feriadu.objects.filter(loron=date1).exists():
				cuti -= 0.5
			if data3.half_hakotu == True and not Feriadu.objects.filter(loron=date2).exists():
				cuti -= 0.5

			#Konta Sisa Loron Cuti
			dif1 = date2 - date1
			for i in range(dif1.days+1):
				day = today + timedelta(days=i)
				totalloron += 1

			#Falta Loron
			dif2 = date1 - today
			for i in range(dif2.days + 1):
				day = today + timedelta(days=i)
				faltaloron += 1
			
			if cuti < data3.total or cuti > data3.total:
				data3.total = cuti
				data3.save()

		#Kondisaun ba lisensa ativu laiha
		else:
			es = "Lisensa"
			data3.status = False
			data3.save()

	except ObjectDoesNotExist:
		es = "Lisensa Laiha"
		data3 = 0000-00-00
	
	#Konta Total Cuti mak foti ona
	annual = Lisensa.objects.filter(funsionariu=data,tipu=1,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	moras = Lisensa.objects.filter(funsionariu=data,tipu=2,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	maternidade = Lisensa.objects.filter(funsionariu=data,tipu=3,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	paternidade = Lisensa.objects.filter(funsionariu=data,tipu=4,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	kazamentu = Lisensa.objects.filter(funsionariu=data,tipu=5,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	lutu = Lisensa.objects.filter(funsionariu=data,tipu=6,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	adat = Lisensa.objects.filter(funsionariu=data,tipu=7,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	mediku = Lisensa.objects.filter(funsionariu=data,tipu=8,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	
	#Kompara total Cuti mak foti ona ho SOP ba Total Cuti
	if annual:
		annual1 -= annual
	if moras:
		moras1 -= moras
	if maternidade:
		maternidade1 -= maternidade
	if paternidade:
		paternidade1 -= paternidade
	if kazamentu:
		kazamentu1 -= kazamentu
	if lutu:
		lutu1 -= lutu
	if adat:
		adat1 -= adat
	if mediku:
		mediku1 -= mediku

	#Fo sai dadus lisensa foti ona
	data4 = Lisensa.objects.filter(funsionariu=data, status=0, loron_hahu__year=year)
	#konta total lisensa mak foti ona
	total_lisensa_foti_ona = Lisensa.objects.filter(funsionariu=data, status=0, loron_hahu__year=year).aggregate(total=Sum('total'))['total']

	#Viajem Lokal
	infoViajem = PessoalViajem.objects.filter(pessoal_viajem=data, viajem__loron_hahu__month=month, viajem__loron_hahu__year=year).aggregate(total=Sum('viajem__total'))['total']

	context = {
		"group": group,
		"title": f"Dadus Funsionariu",
		"data": data,
		"data1": data1,
		"data2": data2,
		"konta_istoria_kontratu": konta_istoria_kontratu,
		"data3": data3,
		"data4": data4,
		"total_lisensa_foti_ona": total_lisensa_foti_ona,
		"totalloron": totalloron,
		"faltaloron": faltaloron,
		"es": es,
		"cuti": cuti,
		"active_funsionariu": "active",
		"page":"detail",
		"annual": annual,
		"moras": moras,
		"maternidade": maternidade,
		"paternidade": paternidade,
		"kazamentu": kazamentu,
		"lutu": lutu,
		"adat": adat,
		"mediku": mediku,
		"annual1": annual1,
		"moras1": moras1,
		"maternidade1": maternidade1,
		"paternidade1": paternidade1,
		"kazamentu1": kazamentu1,
		"lutu1": lutu1,
		"adat1": adat1,
		"mediku1": mediku1,
		"infoViajem": infoViajem,
		"month": month,
	}
	return render(request, "funsionariu.html",context)

#Rejistu Funsionariu Foun
@login_required
@allowed_users(allowed_roles=['admin'])
def addFunsionariu(request):
	group = request.user.groups.all().all()

	if request.method == 'POST':

		_, newid = getlastid(Funsionariu)
		hashid = hash_md5(str(newid))
		_1, newid1 = getlastid(FatinSerbisu)
		hashid1 = hash_md5(str(newid1))

		form = FunsionariuForm(request.POST, request.FILES)
		form1 = FatinSerbisuForm(request.POST, request.FILES)

		if form.is_valid() and form1.is_valid():
			instance = form.save(commit=False)
			instance1 = form1.save(commit=False)

			instance.id = newid
			instance.hashed = hashid
			instance.created_by = request.user
			instance.save()

			instance1.id = newid1
			instance1.hashed = hashid1
			instance1.funsionariu = instance
			instance1.created_by = request.user
			instance1.save()

			messages.success(request, f'Funsionariu Adisiona ho Susesu.')
			return redirect('viewFunsionariu')
	else:
		form = FunsionariuForm()
		form1 = FatinSerbisuForm()
	context = {
		"group": group,
		'page': "form",
		'form': form,
		'form1': form1,
		'title': "Aumenta Funsionariu"
	}
	
	return render(request, 'funsionariu.html', context)

#Hadia dadus Pesoal
@login_required
@allowed_users(allowed_roles=['admin'])
def hadiaFunsionariuIdentidade(request, hashid):
	group = request.user.groups.all().first()
	data = get_object_or_404(Funsionariu, hashed=hashid)

	naran = data.naran
	apelidu = data.apelidu
	nu_id = data.nu_identifikasaun
	nu_fun = data.nu_funsionariu

	if request.method == 'POST':
		form = FunsionariuIdentidadeForm(request.POST, request.FILES, instance=data)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.updated_by = request.user
			instance.save()
			messages.success(request, f'Funsionariu {naran} Altera ho Susesu.')
			return redirect('detailFunsionariu', hashid)
	else:
		form = FunsionariuIdentidadeForm(instance=data)
	context = {
		"group":group,
		'FunsionariuActive':"active",
		'page':"form",
		'naran': naran,
		'apelidu': apelidu,
		'nu_id': nu_id,
		'nu_fun': nu_fun,
		'kon': "est",
		'form': form,
		'title':"Hadia Funsionariu",
	}
	#form.is_bound
	return render(request, 'funsionariu.html', context)

#Hadia dadus kontratu ativu husi Funsionariu ida
@login_required
@allowed_users(allowed_roles=['admin'])
def hadiaKontratuFunsionariu(request, hashid, hashid1):
	group = request.user.groups.all().first()
	data = get_object_or_404(FatinSerbisu, hashed=hashid)
	name = data.funsionariu

	funsionariuData = get_object_or_404(Funsionariu, hashed=hashid1)

	naran = funsionariuData.naran
	apelidu = funsionariuData.apelidu
	nu_id = funsionariuData.nu_identifikasaun
	nu_fun = funsionariuData.nu_funsionariu

	if request.method == 'POST':
		form = FunsionariuFSerbisuForm(request.POST, request.FILES, instance=data)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.updated_by = request.user
			instance.save()
			messages.success(request, f'Fatin Serbisu Funsionariu {name} Altera ho Susesu.')
			return redirect('detailFunsionariu', hashid1)
	else:
		form = FunsionariuFSerbisuForm(instance=data)
	context = {
		"group":group,
		'FunsionariuActive':"active",
		'page':"form",
		'naran': naran,
		'apelidu': apelidu,
		'nu_fun': nu_fun,
		'nu_id': nu_id,
		'kon': "est",
		'form': form,
		'title':"Hadia Kontratu",
	}
	#form.is_bound
	return render(request, 'funsionariu.html', context)

#Estende Kontratu Funsionariu ida
@login_required
@allowed_users(allowed_roles=['admin'])
def estendeKontratuFunsionariu(request, hashid2, hashid1):
	funsionariuData = get_object_or_404(Funsionariu, hashed=hashid1)
	group = request.user.groups.all().all()	

	naran = funsionariuData.naran
	apelidu = funsionariuData.apelidu
	nu_id = funsionariuData.nu_identifikasaun
	nu_fun = funsionariuData.nu_funsionariu

	if request.method == 'POST':
		_, newid = getlastid(FatinSerbisu)
		hashid = hash_md5(str(newid))
		form = FatinSerbisuForm(request.POST, request.FILES)
		if form.is_valid():
			instance = form.save(commit=False)
			instance.id = newid
			instance.hashed = hashid
			instance.funsionariu_id = funsionariuData.id
			instance.created_by = request.user
			instance.isFoun = False
			instance.save()

			fSFatin = get_object_or_404(FatinSerbisu, hashed=hashid2)
			fSFatin.status_kontratu = "0"
			fSFatin.updated_by = request.user
			fSFatin.save()

			messages.success(request, f'Kontratu {naran} {apelidu} estende ho Susesu.')
			return redirect('detailFunsionariu', funsionariuData.hashed)
	else:
		form = FunsionariuFSerbisuForm()
	context = {
		"group": group,
		'page': "form",
		'naran': naran,
		'apelidu': apelidu,
		'nu_fun': nu_fun,
		'nu_id': nu_id,
		'kon': "est",
		'form': form,
		'title': f"Estende Kontratu"
	}
	
	return render(request, 'funsionariu.html', context)

#Rejistu Lisensa Funsionariu
@login_required
@allowed_users(allowed_roles=['admin'])
def rejistuLisensaFunsionariu(request, hashid):
	funsionariuData = get_object_or_404(Funsionariu, hashed=hashid)
	group = request.user.groups.all().all()	

	naran = funsionariuData.naran
	apelidu = funsionariuData.apelidu
	nu_id = funsionariuData.nu_identifikasaun
	nu_fun = funsionariuData.nu_funsionariu
	
	cuti = 0
	half_hahu1 = False
	half_hakotu1 = False

	if request.method == 'POST':
		_, newid = getlastid(Lisensa)
		hashid = hash_md5(str(newid))
		form = FunsionariuLisensaForm(request.POST)

		#Inisia Variable
		year = datetime.today().year
		loron_hakotu = request.POST.get('loron_hakotu')
		half_hakotu = request.POST.get('half_hakotu')
		loron_hahu = request.POST.get('loron_hahu')
		half_hahu = request.POST.get('half_hahu')
		tipu = request.POST.get('tipu')
		obs = request.POST.get('obs')
		diresaun = request.POST.get('diresaun')
		status = True
		sisa_cuti = 0
		user = request.user

		#Total Cuti kada tinan tuir Tipu Cuti
		tipuCut = Tipu.objects.get(id=tipu)
		totTipuCut = int(tipuCut.loron)
				
		#Konta Total Cuti mak atu foti
		date2 = datetime.strptime(loron_hakotu, '%Y-%m-%d')
		date1 = datetime.strptime(loron_hahu, '%Y-%m-%d')
		tot = date2 - date1

		#Konta Total loron Cuti atu foti exkluidu Feriadu Nasional no Toleransia
		for i in range(tot.days + 1):
			day = date1 + timedelta(days=i)
			if day.weekday() < 5 and not Feriadu.objects.filter(loron=day).exists(): # 5 represents Saturday, 6 represents Sunday
				cuti += 1
		
		if half_hahu == "on" and not Feriadu.objects.filter(loron=loron_hahu).exists():
			cuti -= 0.5
			half_hahu1 = True
		if half_hakotu == "on" and not Feriadu.objects.filter(loron=loron_hakotu).exists():
			cuti -= 0.5
			half_hakotu1 = True
		days = cuti

		#Konta Total Cuti mak foti ona
		total_lisensa_foti_ona = Lisensa.objects.filter(funsionariu=funsionariuData,tipu=tipu,loron_hahu__year=year).aggregate(total=Sum('total'))['total']

		if total_lisensa_foti_ona is not None:
			sisa_cuti = totTipuCut - total_lisensa_foti_ona
		else:
			sisa_cuti = totTipuCut

		#Check atu ezekuta Lisensa
		if not Lisensa.objects.filter(funsionariu_id=funsionariuData,tipu=tipu,loron_hahu__year=year).exists():
			#Pedidu lisensa labele boot liu total lisensa mak iha
			if days > totTipuCut:
				messages.success(request, f'Deskulpa! Pedidu lisensa hosi funsionariu ho naran {naran} {apelidu} ba Tipu lisensa {tipuCut.tipu} Boot liu estandarizasaun mak iha. Obrigadu')
				return redirect('detailFunsionariu', funsionariuData.hashed)
			else:
				lisensa = Lisensa.objects.create(id=newid,created_by=user,hashed=hashid,funsionariu=funsionariuData,tipu_id=tipu,loron_hahu=loron_hahu,half_hahu=half_hahu1,loron_hakotu=loron_hakotu,half_hakotu=half_hakotu1,total=cuti,diresaun=diresaun,obs=obs,status=status)
				
				messages.success(request, f'Lisensa hosi funsionariu ho naran {naran} {apelidu} ba tipu Lisensa {tipuCut.tipu} ho loron lisensa: {cuti}, Rejistu ho susesu. Obrigadu')
				return redirect('detailFunsionariu', funsionariuData.hashed)
		elif sisa_cuti > 0:
			#Pedidu lisensa labele boot liu total lisensa mak iha
			if days > sisa_cuti:
				messages.success(request, f'Deskulpa! Pedidu lisensa hosi funsionariu ho naran {naran} {apelidu} ba Tipu lisensa {tipuCut.tipu} ho durasaun loron: {cuti}, Boot liu Lisensa restu mak hela loron:{sisa_cuti}. Obrigadu')
				return redirect('detailFunsionariu', funsionariuData.hashed)
			else:
				lisensa = Lisensa.objects.create(id=newid,created_by=user,hashed=hashid,funsionariu=funsionariuData,tipu_id=tipu,loron_hahu=loron_hahu,half_hahu=half_hahu1,loron_hakotu=loron_hakotu,half_hakotu=half_hakotu1,total=cuti,diresaun=diresaun,obs=obs,status=status)
				
				messages.success(request, f'Lisensa hosi funsionariu ho naran {naran} {apelidu} ba tipu Lisensa {tipuCut.tipu} ho loron lisensa: {cuti}, Rejistu tan ho susesu. Obrigadu')
				return redirect('detailFunsionariu', funsionariuData.hashed)
		else:
			messages.success(request, f'Deskulpa! Lisensa hosi funsionariu ho naran {naran} {apelidu} ba Tipu lisensa {tipuCut.tipu} la disponivel ona. Obrigadu')
			return redirect('detailFunsionariu', funsionariuData.hashed)
	else:
		form = FunsionariuLisensaForm()
	context = {
		"group": group,
		'page': "form",
		'naran': naran,
		'apelidu': apelidu,
		'nu_fun': nu_fun,
		'nu_id': nu_id,
		'kon': "est",
		'form': form,
		'title': f"Lisensa Funsionariu"
	}
	
	return render(request, 'funsionariu.html', context)

#Demite Funsionariu ida
@login_required
@allowed_users(allowed_roles=['admin'])
def demiteKontratuFunsionariu(request, hashid, hashid1):
	funsionariuData = get_object_or_404(Funsionariu, hashed=hashid1)
	group = request.user.groups.all().all()	

	naran = funsionariuData.naran
	apelidu = funsionariuData.apelidu
	nu_id = funsionariuData.nu_identifikasaun
	nu_fun = funsionariuData.nu_funsionariu

	if request.method == 'POST':
		status_kontratu = request.POST.get('status_kontratu')
		obs_kontratu = request.POST.get('obs_kontratu')

		fSFatin = get_object_or_404(FatinSerbisu, hashed=hashid)
		fSFatin.status_kontratu = status_kontratu
		fSFatin.obs_kontratu = obs_kontratu
		fSFatin.updated_by = request.user
		fSFatin.save()

		messages.success(request, f'Kontratu {naran} {apelidu} hapara ho Susesu.')
		return redirect('detailFunsionariu', funsionariuData.hashed)
	else:
		form = FunsionariuTSerbisuForm()
	context = {
		"group": group,
		'page': "form",
		'naran': naran,
		'apelidu': apelidu,
		'nu_fun': nu_fun,
		'nu_id': nu_id,
		'kon': "est",
		'form': form,
		'title': f"Termina Kontratu"
	}
	
	return render(request, 'funsionariu.html', context)

#Hamos dadus Funsionariu nain ida
@login_required
@allowed_users(allowed_roles=['admin'])
def deleteFunsionariu(request, id):
	data = Funsionariu.objects.get(id=id)
	naran = data.naran
	apelidu = data.apelidu
	data.soft_delete()
	messages.warning(request, f'Funsionariu {naran} {apelidu} Hapaga ho Susesu.')
	return redirect('viewFunsionariu')

#Print dadus Funsionariu nain ida
@login_required
@allowed_users(allowed_roles=['admin'])
def printDetalluFunsionariuIda(request, hashid):
	group = request.user.groups.all().all()
	data = get_object_or_404(Funsionariu,hashed=hashid)
	data1 = FatinSerbisu.objects.get(funsionariu=data, status_kontratu__in=[1, 2, 3, 4, 5])
	data2 = FatinSerbisu.objects.filter(funsionariu=data, status_kontratu=0)

	#Inisia Variable Data ho Tinan
	today = datetime.now().date()
	year = datetime.today().year
	cuti = 0.0
	totalloron = 0.0
	faltaloron = 0.0

	annual = 0.0
	moras = 0.0
	maternidade = 0.0
	paternidade = 0.0
	kazamentu = 0.0
	lutu = 0.0
	adat = 0.0
	mediku = 0.0
	annual1 = 20.0
	moras1 = 12.0
	maternidade1 = 65.0
	paternidade1 = 5.0
	kazamentu1 = 1.0
	lutu1 = 1.0
	adat1 = 1.0
	mediku1 = 1.0
	
	try:
		data3 = Lisensa.objects.get(funsionariu=data, status=1)
		date1 = data3.loron_hahu
		date2 = data3.loron_hakotu

		#Kondisaun ba lisensa mak ativu hela
		if today <= date2:
			#Fo Kondisaun ba Lisensa | and today <= date2
			if today >= date1:
				es = "Lisensa Ativu"

			elif today < date1:
				es = "Planu Lisensa"

			#Konta Total Cuti
			dif = date2 - date1

			for i in range(dif.days + 1):
				day = date1 + timedelta(days=i)
				if day.weekday() < 5 and not Feriadu.objects.filter(loron=day, loron__year=year).exists(): # 5 represents Saturday, 6 represents Sunday
					cuti += 1

			if data3.half_hahu == True and not Feriadu.objects.filter(loron=date1).exists():
				cuti -= 0.5
			if data3.half_hakotu == True and not Feriadu.objects.filter(loron=date2).exists():
				cuti -= 0.5

			#Konta Sisa Loron Cuti
			dif1 = date2 - date1
			for i in range(dif1.days+1):
				day = today + timedelta(days=i)
				totalloron += 1

			#Falta Loron
			dif2 = date1 - today
			for i in range(dif2.days + 1):
				day = today + timedelta(days=i)
				faltaloron += 1
			
			if cuti < data3.total or cuti > data3.total:
				data3.total = cuti
				data3.save()

		#Kondisaun ba lisensa ativu laiha
		else:
			es = "Lisensa"
			data3.status = False
			data3.save()

	except ObjectDoesNotExist:
		es = "Lisensa Laiha"
		data3 = 0000-00-00
	
	#Konta Total Cuti mak foti ona
	annual = Lisensa.objects.filter(funsionariu=data,tipu=1,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	moras = Lisensa.objects.filter(funsionariu=data,tipu=2,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	maternidade = Lisensa.objects.filter(funsionariu=data,tipu=4,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	paternidade = Lisensa.objects.filter(funsionariu=data,tipu=5,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	kazamentu = Lisensa.objects.filter(funsionariu=data,tipu=6,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	lutu = Lisensa.objects.filter(funsionariu=data,tipu=7,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	adat = Lisensa.objects.filter(funsionariu=data,tipu=8,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	mediku = Lisensa.objects.filter(funsionariu=data,tipu=9,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	
	#Kompara total CUti mak foti ona ho SOP ba Total Cuti
	if annual:
		annual1 -= annual
	if moras:
		moras1 -= moras
	if maternidade:
		maternidade1 -= maternidade
	if paternidade:
		paternidade1 -= paternidade
	if kazamentu:
		kazamentu1 -= kazamentu
	if lutu:
		lutu1 -= lutu
	if adat:
		adat1 -= adat
	if mediku:
		mediku1 -= mediku

	#Fo sai dadus lisensa foti ona
	data4 = Lisensa.objects.filter(funsionariu=data, status=0, loron_hahu__year=year)
	#konta total lisensa mak foti ona
	total_lisensa_foti_ona = Lisensa.objects.filter(funsionariu=data, status=0, loron_hahu__year=year).aggregate(total=Sum('total'))['total']

	context = {
		"group": group,
		"title": f"Imprimi Dadus Funsionariu",
		"data": data,
		"data1": data1,
		"data2": data2,
		"data3": data3,
		"data4": data4,
		"total_lisensa_foti_ona": total_lisensa_foti_ona,
		"totalloron": totalloron,
		"faltaloron": faltaloron,
		"es": es,
		"cuti": cuti,
		"active_funsionariu": "active",
		"page":"detail",
		"annual": annual,
		"moras": moras,
		"maternidade": maternidade,
		"paternidade": paternidade,
		"kazamentu": kazamentu,
		"lutu": lutu,
		"adat": adat,
		"mediku": mediku,
		"annual1": annual1,
		"moras1": moras1,
		"maternidade1": maternidade1,
		"paternidade1": paternidade1,
		"kazamentu1": kazamentu1,
		"lutu1": lutu1,
		"adat1": adat1,
		"mediku1": mediku1,
	}
	return render(request, 'printDetalluFunsionariuIda.html',context)

#Print dadus lisensa Funsionariu nain ida
@login_required
@allowed_users(allowed_roles=['admin'])
def printLisensaFunsionariuIda(request, hashid):
	group = request.user.groups.all().all()
	data = get_object_or_404(Funsionariu,hashed=hashid)
	data1 = FatinSerbisu.objects.get(funsionariu=data, status_kontratu__in=[1, 2, 3, 4, 5])
	data2 = FatinSerbisu.objects.filter(funsionariu=data, status_kontratu=0)

	#Inisia Variable Data ho Tinan
	today = datetime.now().date()
	year = datetime.today().year
	cuti = 0.0
	totalloron = 0.0
	faltaloron = 0.0

	annual = 0.0
	moras = 0.0
	maternidade = 0.0
	paternidade = 0.0
	kazamentu = 0.0
	lutu = 0.0
	adat = 0.0
	mediku = 0.0
	annual1 = 20.0
	moras1 = 12.0
	maternidade1 = 65.0
	paternidade1 = 5.0
	kazamentu1 = 1.0
	lutu1 = 1.0
	adat1 = 1.0
	mediku1 = 1.0
	
	try:
		data3 = Lisensa.objects.get(funsionariu=data, status=1)
		date1 = data3.loron_hahu
		date2 = data3.loron_hakotu

		#Kondisaun ba lisensa mak ativu hela
		if today <= date2:
			#Fo Kondisaun ba Lisensa | and today <= date2
			if today >= date1:
				es = "Lisensa Ativu"

			elif today < date1:
				es = "Planu Lisensa"

			#Konta Total Cuti
			dif = date2 - date1

			for i in range(dif.days + 1):
				day = date1 + timedelta(days=i)
				if day.weekday() < 5 and not Feriadu.objects.filter(loron=day, loron__year=year).exists(): # 5 represents Saturday, 6 represents Sunday
					cuti += 1

			if data3.half_hahu == True and not Feriadu.objects.filter(loron=date1).exists():
				cuti -= 0.5
			if data3.half_hakotu == True and not Feriadu.objects.filter(loron=date2).exists():
				cuti -= 0.5

			#Konta Sisa Loron Cuti
			dif1 = date2 - date1
			for i in range(dif1.days+1):
				day = today + timedelta(days=i)
				totalloron += 1

			#Falta Loron
			dif2 = date1 - today
			for i in range(dif2.days + 1):
				day = today + timedelta(days=i)
				faltaloron += 1
			
			if cuti < data3.total or cuti > data3.total:
				data3.total = cuti
				data3.save()

		#Kondisaun ba lisensa ativu laiha
		else:
			es = "Lisensa"
			data3.status = False
			data3.save()

	except ObjectDoesNotExist:
		es = "Lisensa Laiha"
		data3 = 0000-00-00
	
	#Konta Total Cuti mak foti ona
	annual = Lisensa.objects.filter(funsionariu=data,tipu=1,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	moras = Lisensa.objects.filter(funsionariu=data,tipu=2,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	maternidade = Lisensa.objects.filter(funsionariu=data,tipu=4,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	paternidade = Lisensa.objects.filter(funsionariu=data,tipu=5,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	kazamentu = Lisensa.objects.filter(funsionariu=data,tipu=6,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	lutu = Lisensa.objects.filter(funsionariu=data,tipu=7,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	adat = Lisensa.objects.filter(funsionariu=data,tipu=8,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	mediku = Lisensa.objects.filter(funsionariu=data,tipu=9,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	
	#Kompara total CUti mak foti ona ho SOP ba Total Cuti
	if annual:
		annual1 -= annual
	if moras:
		moras1 -= moras
	if maternidade:
		maternidade1 -= maternidade
	if paternidade:
		paternidade1 -= paternidade
	if kazamentu:
		kazamentu1 -= kazamentu
	if lutu:
		lutu1 -= lutu
	if adat:
		adat1 -= adat
	if mediku:
		mediku1 -= mediku

	#Fo sai dadus lisensa foti ona
	data4 = Lisensa.objects.filter(funsionariu=data, status=0, loron_hahu__year=year)
	#konta total lisensa mak foti ona
	total_lisensa_foti_ona = Lisensa.objects.filter(funsionariu=data, status=0, loron_hahu__year=year).aggregate(total=Sum('total'))['total']


	context = {
		"group": group,
		"title": f"Imprimi Lisensa Funsionariu",
		"data": data,
		"data1": data1,
		"data2": data2,
		"data3": data3,
		"data4": data4,
		"total_lisensa_foti_ona": total_lisensa_foti_ona,
		"totalloron": totalloron,
		"faltaloron": faltaloron,
		"es": es,
		"cuti": cuti,
		"active_funsionariu": "active",
		"page":"detail",
		"annual": annual,
		"moras": moras,
		"maternidade": maternidade,
		"paternidade": paternidade,
		"kazamentu": kazamentu,
		"lutu": lutu,
		"adat": adat,
		"mediku": mediku,
		"annual1": annual1,
		"moras1": moras1,
		"maternidade1": maternidade1,
		"paternidade1": paternidade1,
		"kazamentu1": kazamentu1,
		"lutu1": lutu1,
		"adat1": adat1,
		"mediku1": mediku1,
		"year": year,
	}
	return render(request, 'printLisensaFunsionariuIda.html',context)

#Print dadus lisensa tuan Funsionariu nain ida
@login_required
@allowed_users(allowed_roles=['admin'])
def printLisensaTuanFunsionariuIda(request, hashid):
	group = request.user.groups.all().all()
	dataLisensaTuan = get_object_or_404(Lisensa,hashed=hashid)
	data = get_object_or_404(Funsionariu,id=dataLisensaTuan.funsionariu_id)
	data1 = FatinSerbisu.objects.get(funsionariu=data, status_kontratu__in=[1, 2, 3, 4, 5])
	data2 = FatinSerbisu.objects.filter(funsionariu=data, status_kontratu=0)

	#Inisia Variable Data ho Tinan
	today = datetime.now().date()
	year = datetime.today().year
	cuti = 0.0
	totalloron = 0.0
	faltaloron = 0.0

	annual = 0.0
	moras = 0.0
	maternidade = 0.0
	paternidade = 0.0
	kazamentu = 0.0
	lutu = 0.0
	adat = 0.0
	mediku = 0.0
	annual1 = 20.0
	moras1 = 12.0
	maternidade1 = 65.0
	paternidade1 = 5.0
	kazamentu1 = 1.0
	lutu1 = 1.0
	adat1 = 1.0
	mediku1 = 1.0
	
	try:
		data3 = Lisensa.objects.get(hashed=hashid)
		date1 = data3.loron_hahu
		date2 = data3.loron_hakotu

		#Kondisaun ba lisensa mak ativu hela
		if today <= date2:
			#Fo Kondisaun ba Lisensa | and today <= date2
			if today >= date1:
				es = "Lisensa Ativu"

			elif today < date1:
				es = "Planu Lisensa"

			#Konta Total Cuti
			dif = date2 - date1

			for i in range(dif.days + 1):
				day = date1 + timedelta(days=i)
				if day.weekday() < 5 and not Feriadu.objects.filter(loron=day, loron__year=year).exists(): # 5 represents Saturday, 6 represents Sunday
					cuti += 1

			if data3.half_hahu == True and not Feriadu.objects.filter(loron=date1).exists():
				cuti -= 0.5
			if data3.half_hakotu == True and not Feriadu.objects.filter(loron=date2).exists():
				cuti -= 0.5

			#Konta Sisa Loron Cuti
			dif1 = date2 - date1
			for i in range(dif1.days+1):
				day = today + timedelta(days=i)
				totalloron += 1

			#Falta Loron
			dif2 = date1 - today
			for i in range(dif2.days + 1):
				day = today + timedelta(days=i)
				faltaloron += 1
			
			if cuti < data3.total or cuti > data3.total:
				data3.total = cuti
				data3.save()

		#Kondisaun ba lisensa ativu laiha
		else:
			es = "Lisensa"
			data3.status = False
			data3.save()

	except ObjectDoesNotExist:
		es = "Lisensa Laiha"
		data3 = 0000-00-00
	
	#Konta Total Cuti mak foti ona
	annual = Lisensa.objects.filter(funsionariu=data,tipu=1,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	moras = Lisensa.objects.filter(funsionariu=data,tipu=2,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	maternidade = Lisensa.objects.filter(funsionariu=data,tipu=4,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	paternidade = Lisensa.objects.filter(funsionariu=data,tipu=5,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	kazamentu = Lisensa.objects.filter(funsionariu=data,tipu=6,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	lutu = Lisensa.objects.filter(funsionariu=data,tipu=7,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	adat = Lisensa.objects.filter(funsionariu=data,tipu=8,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	mediku = Lisensa.objects.filter(funsionariu=data,tipu=9,loron_hahu__year=year).aggregate(total=Sum('total'))['total']
	
	#Kompara total CUti mak foti ona ho SOP ba Total Cuti
	if annual:
		annual1 -= annual
	if moras:
		moras1 -= moras
	if maternidade:
		maternidade1 -= maternidade
	if paternidade:
		paternidade1 -= paternidade
	if kazamentu:
		kazamentu1 -= kazamentu
	if lutu:
		lutu1 -= lutu
	if adat:
		adat1 -= adat
	if mediku:
		mediku1 -= mediku

	#Fo sai dadus lisensa foti ona
	data4 = Lisensa.objects.filter(funsionariu=data, status=0, loron_hahu__year=year)
	#konta total lisensa mak foti ona
	total_lisensa_foti_ona = Lisensa.objects.filter(funsionariu=data, status=0, loron_hahu__year=year).aggregate(total=Sum('total'))['total']


	context = {
		"group": group,
		"title": f"Imprimi Lisensa Funsionariu",
		"data": data,
		"data1": data1,
		"data2": data2,
		"data3": data3,
		"data4": data4,
		"total_lisensa_foti_ona": total_lisensa_foti_ona,
		"totalloron": totalloron,
		"faltaloron": faltaloron,
		"es": es,
		"cuti": cuti,
		"active_funsionariu": "active",
		"page":"detail",
		"annual": annual,
		"moras": moras,
		"maternidade": maternidade,
		"paternidade": paternidade,
		"kazamentu": kazamentu,
		"lutu": lutu,
		"adat": adat,
		"mediku": mediku,
		"annual1": annual1,
		"moras1": moras1,
		"maternidade1": maternidade1,
		"paternidade1": paternidade1,
		"kazamentu1": kazamentu1,
		"lutu1": lutu1,
		"adat1": adat1,
		"mediku1": mediku1,
		"year": year,
		"dt": dataLisensaTuan,
	}
	return render(request, 'printLisensaFunsionariuIda.html',context)


#API Divizaun
class DivizaunListCreateView(generics.ListCreateAPIView):
    queryset = Divizaun.objects.all()
    serializer_class = DivizaunSerializer

#API Funsionariu
class FunsionariuListCreateView(generics.ListCreateAPIView):
    serializer_class = FunsionariuSerializer

    def get_queryset(self):
        return Funsionariu.objects.all()