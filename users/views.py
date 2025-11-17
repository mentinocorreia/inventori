from django.shortcuts import render,redirect, get_object_or_404,HttpResponse
from django.contrib.auth.models import Group,User
from django.contrib.auth.decorators import login_required
from .forms import *
from .models import *
from custom.utils import *
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate
import datetime
from users.decorators import allowed_users

# Create your views here.
@login_required
@allowed_users(allowed_roles=['admin'])
def userlist(request):
	userlist = User.objects.all().exclude(is_staff=True)
	context = {
		"title":"Lista Utilizador PMIS-CNC",
		"userlist":userlist,
		"active_userlist":"active",
		"page":"userlist",
	}
	return render(request, "userlist.html",context)

@login_required
def manageAccount(request):
	group = request.user.groups.all()[0].name
	if request.method == 'POST':
		form = UserUpdateForm(request.POST, instance=request.user)
		
		if form.is_valid():
			form.save()
			messages.success(request, f'Your account has been updated!')
			return redirect('manageAccount')
	else:
		form = UserUpdateForm(instance=request.user)

	context = {
		'group':group,
		'form': form,
		'page': "userlist",
		'title': 'Account Info',
		'legend': 'ACCOUNT INFO',
	}
	return render(request, 'account.html', context)

@login_required
def changeAccountPassword(request):
	group = request.user.groups.all()[0].name
	if request.method == 'POST':
		current_password = request.POST["old_password"]
		new_password = request.POST["new_password"]
		confirm_password = request.POST["confirm_password"]

		user = User.objects.get(id=request.user.id)
		un = user.username
		pwd = new_password
		check = user.check_password(current_password)
		if check==True:
			if new_password == confirm_password:
				user.set_password(new_password)
				user.save()
				authenticate(username = un, password = pwd)
				if request.user.is_authenticated:
					messages.info(request, f'Password troka ho susesu!')
					return redirect('changeAccountPassword')
			else:
				messages.warning(request, f'Password foun {new_password} ho konfirmasaun password {confirm_password} la hanesan!')
				return redirect('changeAccountPassword')
		else:
			messages.warning(request, f'Password {current_password} Laloos!')
			return redirect('changeAccountPassword')

	context = {
		'group':group,
		'title': 'Change Password',
		'legend': 'CHANGE PASSWORD',
	}
	return render(request, 'changeAccountPassword.html', context)

@login_required
@allowed_users(allowed_roles=['admin'])
def addUser(request):
	group = request.user.groups.all()[0].name
	if request.method == 'POST':

		_, newid3 = getlastid(User)
		_, newid2 = getlastid(Profile)
		form = UserFunsionariuForm(request.POST)

		if form.is_valid():
			funsionariu = request.POST.get('funsionariu')
			funsionariuData = Funsionariu.objects.get(id=funsionariu)
			sex = funsionariuData.sexu
			firstname = funsionariuData.naran
			lastname = funsionariuData.apelidu
			email = funsionariuData.email_ofisial
			pob = funsionariuData.fatin_moris
			dob = funsionariuData.data_moris
			image = funsionariuData.imajen

			username = funsionariuData.nu_funsionariu
			password = make_password('password')
			obj2 = User.objects.create(id=newid3,username=username,password=password,first_name=firstname,last_name=lastname,email=email)
			hashid2 = hash_md5(str(newid2))
			obj3 = Profile.objects.create(user=obj2,firstname=firstname,sex=sex,lastname=lastname,pob=pob,dob=dob,image=image,user_created=request.user,hashed=hashid2)
			group_user = Group.objects.get(name="chega_user_pmis")
			user = User.objects.get(pk=newid3)
			user.groups.add(group_user)
			messages.success(request, f'Dadus Utilizador PMIS Rejistu ho Susesu!')
			return redirect('userlist')
	else:
		form = UserFunsionariuForm()
	context = {
		'group':group,
		'title': 'Rejistu Utilizador Operador',
		'legend': 'Rejistu Utilizador Operador',
		'form': form,
		'page': "form",
	}
	return render(request, 'rejistuUtilizador.html', context)

@login_required
@allowed_users(allowed_roles=['admin'])
def resetUserPassword(request,id):
	userData = get_object_or_404(User,id=id)
	password = make_password('password')
	userData.password = password
	userData.save()
	messages.success(request, f'Password ba {userData.username} Reset ho Susesu!')
	return redirect('userlist')

@login_required
@allowed_users(allowed_roles=['admin'])
def desativuUser(request,id):
	userData = get_object_or_404(User,id=id)
	userData.is_active = False
	userData.save()
	messages.success(request, f'User {userData.username} Desativu ho Susesu!')
	return redirect('userlist')

@login_required
@allowed_users(allowed_roles=['admin'])
def ativuUser(request,id):
	userData = get_object_or_404(User,id=id)
	userData.is_active = True
	userData.save()
	messages.success(request, f'User {userData.username} Ativu ho Susesu!')
	return redirect('userlist')

@login_required
@allowed_users(allowed_roles=['admin'])
def deleteUser(request,id):
	user = get_object_or_404(User,id=id)
	user.delete()
	messages.success(request, f'Utilizador ba {user.username} Hamoos ho Susesu!')
	return redirect('userlist')


@login_required
def UserProfile(request):
	group = request.user.groups.all()[0].name
	# pass 1083 77954 2814
	profile = get_object_or_404(Profile, user=request.user)
	context = {
		'group':group,
		'profile':profile,
		'title': 'Profile Utilizador',
		'legend': 'Profile Utilizador',
	}
	return render(request, 'profile.html', context)

@login_required
@allowed_users(allowed_roles=['admin'])
def KonfirmaPasswordProfile(request):
	if request.method == 'GET':
		page = request.GET.get("page")
		password = request.GET.get("password")
		user = get_object_or_404(User, id=request.user.id)
		profile = get_object_or_404(Profile, user=user)
		password1 = make_password(password)
		print(password1)

		if page == "userProfile":
			authentic = authenticate(username = user.username, password = password)
			if authentic:
				messages.success(request, f'Your Password is Authenticated!')
				return redirect('UpdateProfileUtilizador')
			else:	
				messages.warning(request, f'Your Password is not Authenticated!')
				return redirect('UserProfile')
		elif page == "userPhoto":
			authentic = authenticate(username = user.username, password = password)
			if authentic:
				messages.success(request, f'Your Password is Authenticated!')
				return redirect('UpdateUserProfilePhoto', profile.hashed)
			else:	
				messages.warning(request, f'Your Password is not Authenticated!')
				return redirect('UserProfile')
	

@login_required
@allowed_users(allowed_roles=['admin'])
def UpdateProfileUtilizador(request):
	group = request.user.groups.all()[0].name
	profile = get_object_or_404(Profile, user=request.user)
	if request.method == 'POST':
		form = ProfileUpdateForm(request.POST, instance=profile)
		if form.is_valid():
			form.save()
			messages.success(request, f'Your Profile has been updated!')
			return redirect('UserProfile')
	else:
		form = ProfileUpdateForm(instance=profile)

	context = {
		'group':group,
		'form': form,
		'title': 'Update Profile Utilizador',
		'legend': 'Update Profile Utilizador',
	}
	return render(request, 'UpdateProfile.html', context)

@login_required
@allowed_users(allowed_roles=['admin'])
def UpdateUserProfilePhoto(request,hashid):
	group = request.user.groups.all()[0].name
	profile = get_object_or_404(Profile, hashed=hashid)
	if request.method == 'POST':
		form = PhotoProfileUpdateForm(request.POST,request.FILES, instance=profile)
		
		if form.is_valid():
			form.save()
			messages.success(request, f'Your Profile Photo has been updated!')
			return redirect('UserProfile')
	else:
		form = PhotoProfileUpdateForm(instance=profile)

	context = {
		'group':group,
		'form': form,
		'profile': profile,
		'title': 'Update Photo Profile Utilizador',
		'legend': 'Update Photo Profile Utilizador',
	}
	return render(request, 'UpdateProfile.html', context)

@login_required
@allowed_users(allowed_roles=['admin'])
def LoginLogList(request):
	group = request.user.groups.all()[0].name
	listLoginLog = LoginLog.objects.all().order_by('-id')
	context = {
		'group':group,
		'page':"list",
		'objects': listLoginLog,
		'title': 'Lista Log Login SISVU',
		'legend': 'Lista Log Login SISVU',
	}
	return render(request, 'listLoginLog.html', context)	

@login_required
@allowed_users(allowed_roles=['admin'])
def UserLoginHistory(request,hashid):
	group = request.user.groups.all()[0].name
	userData = get_object_or_404(Profile,hashed=hashid)
	loginHistoryList = LoginLog.objects.filter(user__id=userData.user.id).all().order_by('-id')
	context = {
		'group':group,
		'page':"list",
		'objects': loginHistoryList,
		'title': f'Detallu Historia Login husi Operador {userData.firstname} {userData.firstname}',
		'legend': f'Detallu Historia Login husi Operador {userData.firstname} {userData.firstname}',
	}
	return render(request, 'loginLogHistory.html', context)