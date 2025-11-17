from django.shortcuts import render
from datetime import *
from django.contrib.auth.decorators import login_required
from users.decorators import allowed_users
from .models import *

#Hare'e Lisensa Funsionariu hotu
@login_required
def viewLisensaFunsionariu(request):
    year = datetime.today().year
    today = datetime.today()
    data = Lisensa.active_objects.filter(loron_hahu__year=year, status=1).order_by('-status')
    context = {
        'active':"active",
        'page':"list",
        'data':data,
        'today':today,
        'title':"Lista Lisensa Funsionariu",
    }
    
    return render(request,'lisensa.html',context)
