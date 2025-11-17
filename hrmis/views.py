from django.shortcuts import render
from django.db.models import Count
from django.contrib.auth.decorators import login_required
from datetime import *
from django.core.paginator import Paginator
from funsionariu.models import Funsionariu, Divizaun, FatinSerbisu
from lisensa.models import Lisensa
from viajem.models import PessoalViajem, Viajem
from custom.models import Feriadu, Munisipiu

@login_required
def index(request):
    ohin = datetime.today()

    divizaun = Divizaun.objects.all()
    munisipiu = Munisipiu.active_objects.all()
    data_divizaun = []
    data_munisipiu = []

    for div in divizaun:
        total_det = FatinSerbisu.objects.filter(
            divizaun=div,
            status_kontratu=1,
            tipu_kontratu__in=['1','2']
        ).count()
        total_indet = FatinSerbisu.objects.filter(
            divizaun=div,
            status_kontratu=1,
            tipu_kontratu="0",
        ).count()
        total = FatinSerbisu.objects.filter(
            divizaun=div,
            status_kontratu=1
        ).count()

        data_divizaun.append({
            'naran_divizaun': div.sigla,
            'total_det': total_det,
            'total_indet': total_indet,
            'total': total,
        })

    for mun in munisipiu:
        total_kont = FatinSerbisu.objects.filter(
            funsionariu__munisipiu__munisipiu=mun,
            status_kontratu=1,
            tipu_kontratu__in=['1','2']
        ).count()
        total_per = FatinSerbisu.objects.filter(
            funsionariu__munisipiu__munisipiu=mun,
            status_kontratu=1,
            tipu_kontratu="0",
        ).count()
        total_muns = FatinSerbisu.objects.filter(
            funsionariu__munisipiu__munisipiu=mun,
            status_kontratu=1
        ).count()

        data_munisipiu.append({
            'naran_munisipiu': mun.sigla,
            'total_kont': total_kont,
            'total_per': total_per,
            'total_muns': total_muns,
        })

    
    #Inisia Variable Data ho Tinan
    today = datetime.now().date()
    year = datetime.today().year
    month = datetime.today().month
    cuti = 0

    #Konta Funsionariu Determinadu ho Indeterminadu
    determinadu = FatinSerbisu.objects.filter(status_kontratu=1, tipu_kontratu__in=['1','2']).count()
    indeterminadu = FatinSerbisu.objects.filter(status_kontratu=1, tipu_kontratu='0').count()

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
    tinanFuns24 = FatinSerbisu.objects.filter(isFoun=True, kontratu_inisiu__year="2024").count()



#TINAN ATIVU CHART
    jumlah_karyawan = (
        FatinSerbisu.objects
        .filter(kontratu_inisiu__year__range=(2017, ohin.year))
        .values('kontratu_inisiu__year')
        .annotate(total=Count('id'))
        .values_list('kontratu_inisiu__year', 'total')
    )

    tahun = [str(tahun) for tahun, _ in jumlah_karyawan]
    total_karyawan = [jumlah for _, jumlah in jumlah_karyawan]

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
    totPesoalViajemAtivu = PessoalViajem.objects.filter(viajem__loron_remata__gte=today).count()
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
        'tinanFuns24': tinanFuns24,

        'feriadu': feriadu,
		'page_objFeriadu': page_objFeriadu,
		'paginatorFeriadu': paginatorFeriadu,

        'data_divizaun': data_divizaun,
        'data_munisipiu': data_munisipiu,
        
        'tahun': tahun,
        'total_karyawan': total_karyawan,
    }
    return render(request, 'index.html', context)
