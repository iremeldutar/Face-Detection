from django.shortcuts import render, redirect
from .models import Ogrenci

def login_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        # Ogrenci tablosundan username ve password kontrolü
        try:
            ogrenci = Ogrenci.objects.get(username=username, password=password)
            # Giriş başarılı
            return redirect('ogrenci')
        except Ogrenci.DoesNotExist:
            # Kullanıcı adı veya şifre yanlış
            return render(request, 'index.html', {'error': 'Geçersiz kullanıcı adı veya şifre'})

    return render(request, 'index.html')

def ogrenci_sayfasi(request):
    return render(request, 'ogrenci.html')
