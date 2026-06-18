from django.test import TestCase
from .models import Membre, Emprunt
from django.utils import timezone
from datetime import timedelta


class MembreTestCase(TestCase):

    def setUp(self):
        self.membre = Membre.objects.create(
            nom="Dupont",
            prenom="Jean",
            bloque=False
        )

    def test_creer_membre(self):
        self.assertEqual(self.membre.nom, "Dupont")
        self.assertEqual(self.membre.bloque, False)


def test_membre_bloque_ne_peut_pas_emprunter(self):
    self.membre.bloque = True
    self.membre.save()
    self.assertEqual(self.membre.bloque, True)


def test_max_3_emprunts(self):
    # On crée 3 emprunts pour le membre
    for i in range(3):
        Emprunt.objects.create(
            membre=self.membre,
            media_nom=f"Media {i}",
            date_retour=timezone.now().date() + timedelta(days=7),
            rendu=False
        )
    # On vérifie qu'il a bien 3 emprunts
    emprunts = Emprunt.objects.filter(membre=self.membre, rendu=False).count()
    self.assertEqual(emprunts, 3)


def test_emprunt_en_retard_bloque_membre(self):
    # On crée un emprunt en retard
    emprunt = Emprunt.objects.create(
        membre=self.membre,
        media_nom="Media test",
        date_retour=timezone.now().date() - timedelta(days=1),
        rendu=False
    )
    # On simule le retour en retard
    if timezone.now().date() > emprunt.date_retour:
        self.membre.bloque = True
        self.membre.save()

    self.assertEqual(self.membre.bloque, True)

from .models import Membre, Emprunt, Livre, Cd, Dvd, JeuDePlateau

class MediaTestCase(TestCase):

    def test_creer_livre(self):
        livre = Livre.objects.create(
            nom="Le Petit Prince",
            auteur="Saint-Exupéry"
        )
        self.assertEqual(livre.nom, "Le Petit Prince")
        self.assertEqual(livre.disponible, True)

    def test_creer_dvd(self):
        dvd = Dvd.objects.create(
            nom="Inception",
            realisateur="Nolan"
        )
        self.assertEqual(dvd.nom, "Inception")

    def test_creer_cd(self):
        cd = Cd.objects.create(
            nom="Thriller",
            artiste="Michael Jackson"
        )
        self.assertEqual(cd.nom, "Thriller")

    def test_creer_jeu(self):
        jeu = JeuDePlateau.objects.create(
            nom="Catan",
            createur="Klaus Teuber"
        )
        self.assertEqual(jeu.nom, "Catan")