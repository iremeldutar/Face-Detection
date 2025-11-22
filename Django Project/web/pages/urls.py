from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_user, name='login'),
    path('ogrenci/', views.ogrenci_sayfasi, name='ogrenci'),
    path('yoklama/<str:ders_kodu>/', views.yoklama_al, name='yoklama_al')
]
