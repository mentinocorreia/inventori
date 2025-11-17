# serializers.py
from rest_framework import serializers
from .models import Divizaun, Funsionariu, FatinSerbisu


#API Divizaun
class DivizaunSerializer(serializers.ModelSerializer):
    class Meta:
        model = Divizaun
        fields = ['id','divizaun','sigla','hashed']

#API Funsionariu
class FatinSerbisuSingleSerializer(serializers.ModelSerializer):
    class Meta:
        model = FatinSerbisu
        fields = ['divizaun', 'status_kontratu']

class FunsionariuSerializer(serializers.ModelSerializer):
    kontratu = serializers.SerializerMethodField()

    class Meta:
        model = Funsionariu
        fields = ['id', 'nu_funsionariu', 'naran', 'apelidu', 'sexu', 'kontratu', 'hashed']

    def get_kontratu(self, obj):
        # Mengambil satu entri dari tabel FatinSerbisu yang terkait dengan funsionariu
        fatin_serbisu = FatinSerbisu.objects.filter(funsionariu=obj,status_kontratu__in=['1','2','3','4','5']).first()
        if fatin_serbisu:
            return FatinSerbisuSingleSerializer(fatin_serbisu).data
        return None
