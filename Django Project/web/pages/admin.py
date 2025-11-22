from django.contrib import admin
from django.utils.html import format_html
from .models import Ogrenci, DersProgrami, Ogretmen, Yoklama, Devamsizlik,OgrenciFotograf


@admin.register(Ogrenci)
class OgrenciAdmin(admin.ModelAdmin):
    list_display = ("student_id", "first_name", "last_name", "username", "class_name")
    search_fields = ("first_name", "last_name", "username", "class_name")  # Arama çubuğu için
    list_filter = ("class_name",)  # Filtre alanları
    ordering = ("student_id",)  # Varsayılan sıralama


@admin.register(DersProgrami)
class DersProgramiAdmin(admin.ModelAdmin):
    list_display = ("DersKodu", "DersAdi", "Gun", "BaslangicSaati", "BitisSaati", "Ogretmen", "Sinif")
    search_fields = ("DersAdi", "Ogretmen__name", "Sinif")  # Arama çubuğu için
    list_filter = ("Gun", "Ogretmen")  # Filtre alanları
    ordering = ("DersKodu",)  # Varsayılan sıralama


@admin.register(Ogretmen)
class OgretmenAdmin(admin.ModelAdmin):
    list_display = ("teacher_id", "name", "username")
    search_fields = ("name", "username")  # Arama çubuğu için
    ordering = ("teacher_id",)  # Varsayılan sıralama


@admin.register(Yoklama)
class YoklamaAdmin(admin.ModelAdmin):
    list_display = ("yoklama_id", "ders_programi", "ogrenci", "tarih", "durum")
    search_fields = ("ders_programi__DersAdi", "ogrenci__first_name", "ogrenci__last_name")  # Arama çubuğu
    list_filter = ("durum", "tarih")  # Filtre alanları
    ordering = ("-tarih",)  # Varsayılan sıralama (tarihe göre azalan)


@admin.register(Devamsizlik)
class DevamsizlikAdmin(admin.ModelAdmin):
    list_display = ("ogrenci", "ders_programi", "devamsizlik_sayisi")
    search_fields = ("ogrenci__first_name", "ogrenci__last_name", "ders_programi__DersAdi")  # Arama çubuğu
    list_filter = ("ders_programi",)  # Filtre alanları
    ordering = ("-devamsizlik_sayisi",)  # Varsayılan sıralama (devamsızlık sayısına göre azalan)


@admin.register(OgrenciFotograf)
class OgrenciFotografAdmin(admin.ModelAdmin):
    list_display = ('ogrenci', 'eklenme_tarihi')
    list_filter = ('ogrenci',)
    search_fields = ('ogrenci__first_name', 'ogrenci__last_name')