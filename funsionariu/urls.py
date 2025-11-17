from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from funsionariu.views import *

urlpatterns = [

    #Funsionariu
    path('lista-funsionariu/', viewFunsionariu, name='viewFunsionariu'),
    path('funsionariu-kontratu/', viewFunsionariuKontratu, name='viewFunsionariuKontratu'),
    path('detallu-funsionariu/', viewFunsionariuIda, name='viewFunsionariuIda'),
    path('aumenta-funsionariu/', addFunsionariu, name='addFunsionariu'),
    path('hadia-funsionariu_identidade/<str:hashid>/', hadiaFunsionariuIdentidade, name='hadiaFunsionariuIdentidade'),
    path('hadia-kontratu_funsionariu/<str:hashid>/<str:hashid1>/', hadiaKontratuFunsionariu, name='hadiaKontratuFunsionariu'),
    path('hamos-funsionariu/<str:id>/', deleteFunsionariu, name='deleteFunsionariu'),
    path('detallu-funsionariu/<str:hashid>/', detailFunsionariu, name='detailFunsionariu'),
    path('estende-kontratu_funsionariu/<str:hashid2>/<str:hashid1>/', estendeKontratuFunsionariu, name='estendeKontratuFunsionariu'),
    path('rejistu-lisensa_funsionariu/<str:hashid>/', rejistuLisensaFunsionariu, name='rejistuLisensaFunsionariu'),
    path('demite-kontratu_funsionariu/<str:hashid>/<str:hashid1>/', demiteKontratuFunsionariu, name='demiteKontratuFunsionariu'),
    path('print_detallu-funsionariu_ida/<str:hashid>/', printDetalluFunsionariuIda, name='printDetalluFunsionariuIda'),
    path('print_lisensa-funsionariu_ida/<str:hashid>/', printLisensaFunsionariuIda, name='printLisensaFunsionariuIda'),
    path('print_lisensa-uluk-funsionariu_ida/<str:hashid>/', printLisensaTuanFunsionariuIda, name='printLisensaTuanFunsionariuIda'),

    #API
    path('api/funsionariu/', FunsionariuListCreateView.as_view(), name='FunsionariuListCreateView'),
    path('api/divizaun/', DivizaunListCreateView.as_view(), name='FunsionariuListCreateView'),
     
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
