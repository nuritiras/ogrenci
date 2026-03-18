from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Ogrenci
import json

def ogrenci_list(request):
    # GET isteği: Tüm öğrencileri listeler
    ogrenciler = list(Ogrenci.objects.values())
    return JsonResponse(ogrenciler, safe=False)

@csrf_exempt  # Dışarıdan gelen POST isteğine izin vermek için gerekli
def ogrenci_ekle(request):
    if request.method == "POST":
        data = json.loads(request.body)
        Ogrenci.objects.create(
            ad=data["ad"],
            soyad=data["soyad"],
            yas=data["yas"]
        )
        return JsonResponse({"mesaj": "Öğrenci eklendi"}, status=201)

@csrf_exempt  # Dışarıdan gelen PUT isteğine izin vermek için
def ogrenci_guncelle(request, id):
    if request.method == "PUT":
        try:
            ogrenci = Ogrenci.objects.get(id=id)
            data = json.loads(request.body)
            
            # Verileri güncelle
            ogrenci.ad = data.get("ad", ogrenci.ad)
            ogrenci.soyad = data.get("soyad", ogrenci.soyad)
            ogrenci.yas = data.get("yas", ogrenci.yas)
            ogrenci.save()
            
            return JsonResponse({"mesaj": "Öğrenci güncellendi"}, status=200)
        except Ogrenci.DoesNotExist:
            return JsonResponse({"hata": "Öğrenci bulunamadı"}, status=404)

@csrf_exempt  # Dışarıdan gelen DELETE isteğine izin vermek için
def ogrenci_sil(request, id):
    if request.method == "DELETE":
        try:
            ogrenci = Ogrenci.objects.get(id=id)
            ogrenci.delete()
            return JsonResponse({"mesaj": "Öğrenci silindi"}, status=200)
        except Ogrenci.DoesNotExist:
            return JsonResponse({"hata": "Öğrenci bulunamadı"}, status=404)