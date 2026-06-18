from django import forms
from .models import Membre, Emprunt, Livre, Dvd, Cd, JeuDePlateau


class MembreForm(forms.ModelForm):
    class Meta:
        model = Membre
        fields = ['nom', 'prenom']

class EmpruntForm(forms.ModelForm):
    class Meta:
        model = Emprunt
        fields = ['membre', 'media_nom']

class LivreForm(forms.ModelForm):
    class Meta:
        model = Livre
        fields = ['nom', 'auteur']

class DvdForm(forms.ModelForm):
    class Meta:
        model = Dvd
        fields = ['nom', 'realisateur']

class CdForm(forms.ModelForm):
    class Meta:
        model = Cd
        fields = ['nom', 'artiste']

class JeuDePlateauForm(forms.ModelForm):
    class Meta:
        model = JeuDePlateau
        fields = ['nom', 'createur']