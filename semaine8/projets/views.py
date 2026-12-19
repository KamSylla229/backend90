from django.shortcuts import render
# dans views.py
from django.http import HttpResponse

def accueil(request):
    return HttpResponse("Mes projets")

# Create your views here.
