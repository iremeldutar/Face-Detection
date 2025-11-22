from django.contrib import admin
from django.urls import path
from account.aview import login_user, ogrenci_home, ogretmen_home
from yoklama.views import ogrenci_sayfasi, yoklamaalma, yoklama_al  # yoklama_al import edildi

urlpatterns = [
    path('admin/', admin.site.urls),  # Admin paneli
    path('', login_user, name='home'),  # Ana sayfa olarak login_user atanmış
    path('ogrenci-home/', ogrenci_home, name='ogrenci_home'),    
    path('ogretmen-home/', ogretmen_home, name='ogretmen_home'),
    path('ogrenci/sayfa/', ogrenci_sayfasi, name='ogrenci_sayfasi'),  
    path('yoklama/<str:ders_kodu>/', yoklama_al, name='yoklama_al'),  # Doğru import edilmiş fonksiyon
]
