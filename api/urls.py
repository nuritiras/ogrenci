from django.urls import path
from . import views

urlpatterns = [
    path("ogrenciler/", views.ogrenci_list),
    path("ogrenci-ekle/", views.ogrenci_ekle),
    path("ogrenci-guncelle/<int:id>/", views.ogrenci_guncelle),
    path("ogrenci-sil/<int:id>/", views.ogrenci_sil),
]
