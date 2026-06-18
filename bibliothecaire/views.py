from django.shortcuts import render, redirect
from .models import Livre, Dvd, Cd, JeuDePlateau, Membre, Emprunt
from .forms import MembreForm, EmpruntForm, LivreForm, DvdForm, CdForm, JeuDePlateauForm
from datetime import timedelta
from django.utils import timezone


def liste_medias(request):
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
    return render(request, 'bibliothecaire/liste_medias.html', context)


def creer_membre(request):
    if request.method == 'POST':
        form = MembreForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_membres')
    else:
        form = MembreForm()

    return render(request, 'bibliothecaire/creer_membre.html', {'form': form})

def liste_membres(request):
    membres = Membre.objects.all()
    return render(request, 'bibliothecaire/liste_membres.html', {'membres': membres})


def modifier_membre(request, id):
    membre = Membre.objects.get(id=id)
    if request.method == 'POST':
        form = MembreForm(request.POST, instance=membre)
        if form.is_valid():
            form.save()
            return redirect('liste_membres')
    else:
        form = MembreForm(instance=membre)

    return render(request, 'bibliothecaire/modifier_membre.html', {'form': form})

def supprimer_membre(request, id):
    membre = Membre.objects.get(id=id)
    membre.delete()
    return redirect('liste_membres')


def creer_emprunt(request):
    if request.method == 'POST':
        form = EmpruntForm(request.POST)
        if form.is_valid():
            emprunt = form.save(commit=False)
            membre = emprunt.membre

            # Contrainte 1 : max 3 emprunts
            emprunts_en_cours = Emprunt.objects.filter(
                membre=membre,
                rendu=False
            ).count()
            if emprunts_en_cours >= 3:
                return render(request, 'bibliothecaire/creer_emprunt.html', {
                    'form': form,
                    'erreur': 'Ce membre a déjà 3 emprunts en cours !'
                })

            # Contrainte 2 : membre bloqué
            if membre.bloque:
                return render(request, 'bibliothecaire/creer_emprunt.html', {
                    'form': form,
                    'erreur': 'Ce membre est bloqué !'
                })

            # On calcule la date de retour
            emprunt.date_retour = timezone.now().date() + timedelta(days=7)
            emprunt.save()
            return redirect('liste_membres')
    else:
        form = EmpruntForm()

    return render(request, 'bibliothecaire/creer_emprunt.html', {'form': form})

def ajouter_livre(request):
    if request.method == 'POST':
        form = LivreForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_medias')
    else:
        form = LivreForm()
    return render(request, 'bibliothecaire/ajouter_media.html', {'form': form, 'type_media': 'Livre'})

def ajouter_dvd(request):
    if request.method == 'POST':
        form = DvdForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_medias')
    else:
        form = DvdForm()
    return render(request, 'bibliothecaire/ajouter_media.html', {'form': form, 'type_media': 'DVD'})

def ajouter_cd(request):
    if request.method == 'POST':
        form = CdForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_medias')
    else:
        form = CdForm()
    return render(request, 'bibliothecaire/ajouter_media.html', {'form': form, 'type_media': 'CD'})

def ajouter_jeu(request):
    if request.method == 'POST':
        form = JeuDePlateauForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_medias')
    else:
        form = JeuDePlateauForm()
    return render(request, 'bibliothecaire/ajouter_media.html', {'form': form, 'type_media': 'Jeu de plateau'})


def rentrer_emprunt(request, id):
    emprunt = Emprunt.objects.get(id=id)
    membre = emprunt.membre

    # On marque l'emprunt comme rendu
    emprunt.rendu = True
    emprunt.save()

    # On vérifie si le membre est en retard
    if timezone.now().date() > emprunt.date_retour:
        membre.bloque = True
        membre.save()

    return redirect('liste_emprunts')

def liste_emprunts(request):
    emprunts = Emprunt.objects.filter(rendu=False)
    return render(request, 'bibliothecaire/liste_emprunts.html', {'emprunts': emprunts})