from django.urls import path
from . import views

urlpatterns = [
    path('', views.dersler),
    path('list', views.dersler),
    path('details', views.details),
    
]
