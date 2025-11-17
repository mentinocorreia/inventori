from django.urls import path
# import class View
from . import views

urlpatterns = [
    path('lista-utilizador/', views.userlist, name="userlist"),
	path('manage-user-account/', views.manageAccount, name="manageAccount"),
	path('change-user-password/', views.changeAccountPassword, name="changeAccountPassword"),

	path('rejistu/user/',views.addUser, name="addUser"),

	path('reset-user-password/<str:id>', views.resetUserPassword, name="resetUserPassword"),
	path('delete-user/<str:id>', views.deleteUser, name="deleteUser"),
	path('ativu-user/<str:id>', views.ativuUser, name="ativuUser"),
	path('desativu-user/<str:id>', views.desativuUser, name="desativuUser"),

	path('Profile/Utilizador/',views.UserProfile, name="UserProfile"),
	path('Update/Profile/Utilizador/',views.UpdateProfileUtilizador, name="UpdateProfileUtilizador"),
	path('Update/Photo/Profile/Utilizador/<str:hashid>',views.UpdateUserProfilePhoto, name="UpdateUserProfilePhoto"),
	
	path('Konfirma/Password/Utilizador/',views.KonfirmaPasswordProfile, name="KonfirmaPasswordProfile"),
	
	path('login/history/<str:hashid>',views.UserLoginHistory, name="user-login-history"),

#	path('Backup/dadus/sisvu/',views.BackupDadusSISVU, name="BackupDadusSISVU"),
	path('Login/log/list/',views.LoginLogList, name="Login-Log-List"),
]
