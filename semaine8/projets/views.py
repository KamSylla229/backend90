from django.shortcuts import render
# dans views.py

from .models import Projet
def accueil(request):
    projets = Projet.objects.all()
    return render(request, "projets/accueil.html", {"projets": projets})

