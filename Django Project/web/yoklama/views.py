from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.contrib import messages
from pages.models import Ogrenci, DersProgrami, Yoklama, Devamsizlik, Ogretmen
from datetime import datetime
from account import aview
from yoklama.yüztanıma import run_face_recognition


def ogrenci_sayfasi(request):
    username = request.session.get('username')
    if not username:
        messages.error(request, "Lütfen önce giriş yapınız.")
        return redirect('login')

    
    ogrenci = get_object_or_404(Ogrenci, username=username)

   
    ders_programi = DersProgrami.objects.filter(Ogrenci_Dersleri=ogrenci)

    
    return render(request, 'pages/ogrenci.html', {
        'ogrenci': ogrenci,
        'ders_programi': ders_programi,
    })

def yoklamaalma(request, ders_kodu):
    ders = get_object_or_404(DersProgrami, DersKodu=ders_kodu)

    return render(request, 'yoklamaalma.html', {
        'ders': ders,
    })

def yoklama_al(request, ders_kodu):
    try:
        username = request.session.get('username')
        if not username:
            messages.error(request, "Lütfen önce giriş yapınız.")
            return redirect('login')

        ogrenci = get_object_or_404(Ogrenci, username=username)
        ders = get_object_or_404(DersProgrami, DersKodu=ders_kodu)

        
        recognized_id = run_face_recognition()
        print(f"Tanınan ID: {recognized_id}")

        if not recognized_id or recognized_id != ogrenci.student_id:
            return JsonResponse({'message': 'Yüz tanıma başarısız veya eşleşme bulunamadı.'})

       
        if ders.toplam_hafta > 0:
            ders.toplam_hafta -= 1
            ders.save()

       
        if ders.toplam_hafta <= 4:
            return JsonResponse({'message': f'{ogrenci.first_name} {ogrenci.last_name} artık {ders.DersAdi} dersinden kalmıştır.'})

        return JsonResponse({'message': 'Yoklama başarıyla alındı', 'ders': ders.DersAdi})
    except Exception as e:
        print(f"Yoklama sırasında hata: {e}")
        return JsonResponse({'message': f"Yoklama sırasında bir hata oluştu: {e}"})

def ogretmen_goruntuleme(request):
    username = request.session.get('username')
    if not username:
        messages.error(request, "Lütfen önce giriş yapınız.")
        return redirect('login')

    ogretmen = get_object_or_404(Ogretmen, username=username)

    dersler = DersProgrami.objects.filter(Ogretmen=ogretmen)
    ders_ogrenciler = {}
    for ders in dersler:
        yoklamalar = ders.yoklamalar.all()
        ders_ogrenciler[ders] = {
            'yoklamalar': yoklamalar,
            'istatistik': {
                'katilan': yoklamalar.filter(durum=True).count(),
                'katilmayan': yoklamalar.filter(durum=False).count(),
            }
        }

    return render(request, 'ogretmen.html', {
        'ogretmen': ogretmen,
        'ders_ogrenciler': ders_ogrenciler
    })
