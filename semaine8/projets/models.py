from django.db import models
from django.http import HttpResponse




class Projet(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    cree_le = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nom

class Tache(models.Model):
    projet = models.ForeignKey(Projet, on_delete=models.CASCADE, related_name='taches')
    titre = models.CharField(max_length=200)
    fait = models.BooleanField(default=False)
    cree_le = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.titre
    
    
# Create your models here.
