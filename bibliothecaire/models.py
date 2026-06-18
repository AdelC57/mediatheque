from django.db import models
from django.template.context_processors import media
from django.utils import timezone
from datetime import timedelta


class Media(models.Model):
    nom = models.CharField(max_length=200)
    date_emprunt = models.DateField(null=True, blank=True)
    disponible = models.BooleanField(default=True)

    class Meta:
        abstract = True

    def __str__(self):
        return self.nom

class Livre(Media):
    auteur = models.CharField(max_length=200)

class Dvd(Media):
    realisateur = models.CharField(max_length=200)

class Cd(Media):
    artiste = models.CharField(max_length=200)

class JeuDePlateau(models.Model):
    nom = models.CharField(max_length=200)
    createur = models.CharField(max_length=200)

class Membre(models.Model):
    nom = models.CharField(max_length=200)
    prenom = models.CharField(max_length=200)
    bloque = models.BooleanField(default=False)

class Emprunt(models.Model):
    membre = models.ForeignKey(Membre, on_delete=models.CASCADE)
    media_nom = models.CharField(max_length=200)
    date_emprunt = models.DateField(default=timezone.now)
    date_retour = models.DateField()
    rendu = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.membre.nom} - {self.media_nom}"