from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from datetime import *
from django.core.paginator import Paginator
from funsionariu.models import Funsionariu, Divizaun, FatinSerbisu
from lisensa.models import Lisensa
from viajem.models import PessoalViajem, Viajem
from custom.models import Feriadu

@login_required
def index(request):
    data_divizaun = Divizaun.objects.all()
    
    #Inisia Variable Data ho Tinan
    today = datetime.now().date()
    year = datetime.today().year
    month = datetime.today().month
    cuti = 0
    
#    loopingdivizaun = []

#DIVIZAUN CHART
    #Konta GAO
    gaodet = FatinSerbisu.objects.filter(divizaun_id=1, status_kontratu=1, tipu_kontratu="Determinadu").count()
    gaoidet = FatinSerbisu.objects.filter(divizaun_id=1, status_kontratu=1, tipu_kontratu="Indeterminadu").count()
    total_gao = FatinSerbisu.objects.filter(divizaun_id=1, status_kontratu=1).count()

    #Konta DFO
    dfodet = FatinSerbisu.objects.filter(divizaun_id=7, status_kontratu=1, tipu_kontratu="Determinadu").count()
    dfoidet = FatinSerbisu.objects.filter(divizaun_id=7, status_kontratu=1, tipu_kontratu="Indeterminadu").count()
    total_dfo = FatinSerbisu.objects.filter(divizaun_id=7, status_kontratu=1).count()

    #Konta DREKA
    drekadet = FatinSerbisu.objects.filter(divizaun_id=5, status_kontratu=1, tipu_kontratu="Determinadu").count()
    drekaidet = FatinSerbisu.objects.filter(divizaun_id=5, status_kontratu=1, tipu_kontratu="Indeterminadu").count()
    total_dreka = FatinSerbisu.objects.filter(divizaun_id=5, status_kontratu=1).count()

    #Konta DPAI
    dpaidet = FatinSerbisu.objects.filter(divizaun_id=2, status_kontratu=1, tipu_kontratu="Determinadu").count()
    dpaiidet = FatinSerbisu.objects.filter(divizaun_id=2, status_kontratu=1, tipu_kontratu="Indeterminadu").count()
    total_dpai = FatinSerbisu.objects.filter(divizaun_id=2, status_kontratu=1).count()

    #Konta DEF
    defdet = FatinSerbisu.objects.filter(divizaun_id=4, status_kontratu=1, tipu_kontratu="Determinadu").count()
    defidet = FatinSerbisu.objects.filter(divizaun_id=4, status_kontratu=1, tipu_kontratu="Indeterminadu").count()
    total_def = FatinSerbisu.objects.filter(divizaun_id=4, status_kontratu=1).count()

    #Konta DSS
    dssdet = FatinSerbisu.objects.filter(divizaun_id=3, status_kontratu=1, tipu_kontratu="Determinadu").count()
    dssidet = FatinSerbisu.objects.filter(divizaun_id=3, status_kontratu=1, tipu_kontratu="Indeterminadu").count()
    total_dss = FatinSerbisu.objects.filter(divizaun_id=3, status_kontratu=1).count()

    #Konta DDIRU
    ddirudet = FatinSerbisu.objects.filter(divizaun_id=6, status_kontratu=1, tipu_kontratu="Determinadu").count()
    ddiruidet = FatinSerbisu.objects.filter(divizaun_id=6, status_kontratu=1, tipu_kontratu="Indeterminadu").count()
    total_ddiru = FatinSerbisu.objects.filter(divizaun_id=6, status_kontratu=1).count()

    #Konta Funsionariu Determinadu ho Indeterminadu
    determinadu = FatinSerbisu.objects.filter(status_kontratu=1, tipu_kontratu='Determinadu').count()
    indeterminadu = FatinSerbisu.objects.filter(status_kontratu=1, tipu_kontratu='Indeterminadu').count()

    #Kalkulasaun Total Funsionariu
    funsionariu = determinadu + indeterminadu

    #Kalkulasaun Jender
    mane = Funsionariu.objects.filter(sexu='Mane').count()
    feto = Funsionariu.objects.filter(sexu='Feto').count()

    #Tot Funs
    totFuns = mane + feto


    #Konta Persentajem Funsionariu
    if funsionariu > 0:
        persenfuns = funsionariu / totFuns * 100
    else:
        persenfuns = 0

    #Konta Persentajem Determinadu
    if determinadu > 0:
        persendet = determinadu / funsionariu * 100
    else:
        persendet = 0

    #Konta Persentajem Determinadu
    if indeterminadu > 0:
        persenindet = indeterminadu / funsionariu * 100
    else:
        persenindet = 0


#TINAN REKRUTAMENTU CHART
    #Statistika Funsionariu Foun kada Tinan
    tinanFuns17 = FatinSerbisu.objects.filter(isFoun=True, kontratu_inisiu__year="2017").count()
    tinanFuns18 = FatinSerbisu.objects.filter(isFoun=True, kontratu_inisiu__year="2018").count()
    tinanFuns19 = FatinSerbisu.objects.filter(isFoun=True, kontratu_inisiu__year="2019").count()
    tinanFuns20 = FatinSerbisu.objects.filter(isFoun=True, kontratu_inisiu__year="2020").count()
    tinanFuns21 = FatinSerbisu.objects.filter(isFoun=True, kontratu_inisiu__year="2021").count()
    tinanFuns22 = FatinSerbisu.objects.filter(isFoun=True, kontratu_inisiu__year="2022").count()
    tinanFuns23 = FatinSerbisu.objects.filter(isFoun=True, kontratu_inisiu__year="2023").count()



#TINAN ATIVU CHART
    #Statistika Funsionariu Ativu kada Tinan
    tottinanFuns17 = FatinSerbisu.objects.filter(kontratu_inisiu__year="2017").count()
    tottinanFuns18 = FatinSerbisu.objects.filter(kontratu_inisiu__year="2018").count()
    tottinanFuns19 = FatinSerbisu.objects.filter(kontratu_inisiu__year="2019").count()
    tottinanFuns20 = FatinSerbisu.objects.filter(kontratu_inisiu__year="2020").count()
    tottinanFuns21 = FatinSerbisu.objects.filter(kontratu_inisiu__year="2021").count()
    tottinanFuns22 = FatinSerbisu.objects.filter(kontratu_inisiu__year="2022").count()
    tottinanFuns23 = FatinSerbisu.objects.filter(kontratu_inisiu__year="2023").count()

    #Lisensa Ativu
    lisensa1 = Lisensa.objects.filter(status=True)

    for lisensa_funs in lisensa1:
        if lisensa_funs.loron_hakotu < today:
            lisensa_funs.status = False
            lisensa_funs.save()

    lisensa2 = Lisensa.objects.filter(status=True)

    #Check Feriadu ho Toleransia ba lisensa
    for lisensa_funs in lisensa2:
        cuti = 0
        date1 = lisensa_funs.loron_hahu
        date2 = lisensa_funs.loron_hakotu
        dif = date2 - date1
        for i in range(dif.days + 1):
            day = date1 + timedelta(days=i)
            if day.weekday() < 5 and not Feriadu.objects.filter(loron=day, loron__year=year).exists():
                cuti += 1
        if lisensa_funs.half_hahu == True and not Feriadu.objects.filter(loron=date1, loron__year=year).exists():
            cuti -= 0.5
        if lisensa_funs.half_hakotu == True and not Feriadu.objects.filter(loron=date2, loron__year=year).exists():
            cuti -= 0.5
        if cuti < lisensa_funs.total or cuti > lisensa_funs.total:
            lisensa_funs.total = cuti
            lisensa_funs.save()

    #Box Lisensa
    totLisensaAtivu = Lisensa.objects.filter(status=1,).count()
    #Konta Lisensa Ativu
    if totLisensaAtivu > 0:
        #persenLisensaAtivu = totLisensaAtivu / funsionariu * 100
        persenLisensaAtivu = float(totLisensaAtivu) / float(funsionariu) * 100
        persenLisensaAtivu = int(persenLisensaAtivu)
    else:
        persenLisensaAtivu = 0

    #Box Viajem
    #totViajemAtivu = Viajem.objects.filter(loron_hahu__lte=today, loron_remata__gte=today).count()
    #totViajemAtivu = Viajem.objects.filter(loron_remata__gte=today).count()
    totPesoalViajemAtivu = PessoalViajem.objects.filter(viajem__loron_hahu__gte=today).count()
    if totPesoalViajemAtivu > 0:
        persenPessoaViajemAtivu = float(totPesoalViajemAtivu) / float(funsionariu) * 100
        persenPessoaViajemAtivu = int(persenPessoaViajemAtivu)
    else:
        persenPessoaViajemAtivu = 0


    #Feriadu
    feriadu = Feriadu.active_objects.filter(loron__month=month).order_by('loron')
    paginatorFeriadu = Paginator(feriadu, 4)
    page_numberFeriadu = request.GET.get('active_page')
    page_objFeriadu = paginatorFeriadu.get_page(page_numberFeriadu)

    context = {
        'totLisensaAtivu': totLisensaAtivu,
        'persenLisensaAtivu': persenLisensaAtivu,
        
        'totPesoalViajemAtivu': totPesoalViajemAtivu,
        'persenPessoaViajemAtivu': persenPessoaViajemAtivu,

        'mane': mane,
        'feto': feto,
        'totFuns': totFuns,

        'gaodet': gaodet,
        'gaoidet': gaoidet,
        'tgao': total_gao,
        
        'dfodet': dfodet,
        'dfoidet': dfoidet,
        'tdfo': total_dfo,
        
        'drekadet': drekadet,
        'drekaidet': drekaidet,
        'tdreka': total_dreka,
        
        'dpaidet': dpaidet,
        'dpaiidet': dpaiidet,
        'tdpai': total_dpai,
        
        'defdet': defdet,
        'defidet': defidet,
        'tdef': total_def,
        
        'dssdet': dssdet,
        'dssidet': dssidet,
        'tdss': total_dss,
        
        'ddirudet': ddirudet,
        'ddiruidet': ddiruidet,
        'tddiru': total_ddiru,
        
        'today': today,

        
        'persenfuns': persenfuns,
        'funsionariu': funsionariu,
        'determinadu': determinadu,
        'persendet': persendet,
        'indeterminadu': indeterminadu,
        'persenindet': persenindet,

        'tinanFuns17': tinanFuns17,
        'tinanFuns18': tinanFuns18,
        'tinanFuns19': tinanFuns19,
        'tinanFuns20': tinanFuns20,
        'tinanFuns21': tinanFuns21,
        'tinanFuns22': tinanFuns22,
        'tinanFuns23': tinanFuns23,

        'tottinanFuns17': tottinanFuns17,
        'tottinanFuns18': tottinanFuns18,
        'tottinanFuns19': tottinanFuns19,
        'tottinanFuns20': tottinanFuns20,
        'tottinanFuns21': tottinanFuns21,
        'tottinanFuns22': tottinanFuns22,
        'tottinanFuns23': tottinanFuns23,

        'feriadu': feriadu,
		'page_objFeriadu': page_objFeriadu,
		'paginatorFeriadu': paginatorFeriadu,
    }
    return render(request, 'index.html', context)