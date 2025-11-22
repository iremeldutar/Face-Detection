from django.shortcuts import render, redirect
from django.contrib import messages
from pages.models import Ogrenci, Ogretmen, DersProgrami
from account.forms import OgrenciLoginForm, OgretmenLoginForm


def login_user(request):
    ogrenci_form = OgrenciLoginForm()
    ogretmen_form = OgretmenLoginForm()

    if request.method == 'POST':
        if 'ogrenci_login' in request.POST:  
            ogrenci_form = OgrenciLoginForm(request.POST)
            if ogrenci_form.is_valid():
                username = ogrenci_form.cleaned_data.get('username')
                password = ogrenci_form.cleaned_data.get('password')
                try:
                    ogrenci = Ogrenci.objects.get(username=username, password=password)
                    request.session['username'] = ogrenci.username  # Oturumda kullanıcı adını sakla
                    messages.success(request, f"Hoşgeldiniz, {ogrenci.first_name} {ogrenci.last_name}!")
                    return redirect('ogrenci_home')
                except Ogrenci.DoesNotExist:
                    messages.error(request, "Hatalı öğrenci giriş bilgileri!")
        elif 'ogretmen_login' in request.POST:  
            ogretmen_form = OgretmenLoginForm(request.POST)
            if ogretmen_form.is_valid():
                username = ogretmen_form.cleaned_data.get('username')
                password = ogretmen_form.cleaned_data.get('password')
                try:
                    ogretmen = Ogretmen.objects.get(username=username, password=password)
                    request.session['username'] = ogretmen.username 
                    messages.success(request, f"Hoşgeldiniz, {ogretmen.name}!")
                    return redirect('ogretmen_home')
                except Ogretmen.DoesNotExist:
                    messages.error(request, "Hatalı öğretmen giriş bilgileri!")

    return render(request, 'index.html', {
        'ogrenci_form': ogrenci_form,
        'ogretmen_form': ogretmen_form,
    })


def ogrenci_home(request):
    username = request.session.get('username')  

    try:
        ogrenci = Ogrenci.objects.get(username=username)
        ders_programi = DersProgrami.objects.filter(Ogrenci_Dersleri=ogrenci)  
    except Ogrenci.DoesNotExist:
        messages.error(request, "Giriş yapmanız gerekiyor!")
        return redirect('home')

    return render(request, 'ogrenci.html', {
        'ogrenci': ogrenci,
        'ders_programi': ders_programi,
    })


def ogretmen_home(request):
    username = request.session.get('username')  

    try:
        ogretmen = Ogretmen.objects.get(username=username)
        dersler = DersProgrami.objects.filter(Ogretmen=ogretmen)  
    except Ogretmen.DoesNotExist:
        messages.error(request, "Giriş yapmanız gerekiyor!")
        return redirect('home')

    return render(request, 'ogretmen.html', {
        'ogretmen': ogretmen,
        'dersler': dersler,
    })
