from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.conf import settings

from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('', views.index),

    path('accounts/', include('myauth.urls')),

    path('custom/', include('custom.urls')),

    path('funsionariu/', include('funsionariu.urls')),

    path('salariu/', include('salariu.urls')),

    path('lisensa/', include('lisensa.urls')),

    path('viajem/', include('viajem.urls')),

    path('users/', include('users.urls')),

]

if settings.DEBUG:
    urlpatterns += staticfiles_urlpatterns()
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
