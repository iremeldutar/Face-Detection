from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def dersler(request):
    return HttpResponse('<h1>Ders Listesi</h1>')
def details(request):
    return HttpResponse('Derslerin Detay Sayfası')
