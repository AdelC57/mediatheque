from django.shortcuts import render
from bibliothecaire.models import Livre, Dvd, Cd, JeuDePlateau

def liste_medias_membre(request):
    livres = Livre.objects.all()
    dvds = Dvd.objects.all()
    cds = Cd.objects.all()
    jeux = JeuDePlateau.objects.all()

    context = {
        'livres': livres,
        'dvds': dvds,
        'cds': cds,
        'jeux': jeux,
    }
    return render(request, 'membre/liste_medias.html', context)