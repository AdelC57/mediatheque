# Rapport de projet — Logiciel de gestion de médiathèque

**Étudiant :** Anne-Catherine Adelon
**Repository GitHub :** https://github.com/AdelC57/mediatheque
**Technologies utilisées :** Python 3.14, Django 6.0, SQLite

---

## 1. Étude et correctifs du code fourni

Le code de départ fourni par le précédent développeur présentait plusieurs problèmes :

- **Mauvaise organisation du fichier** : le point d'entrée du programme (`if __name__ == '__main__'`) était placé avant la définition des classes, ce qui n'a pas de sens en Python puisque les classes doivent être définies avant d'être utilisées.
- **Non-respect des conventions de nommage** (PEP 8) : les classes étaient nommées en minuscules (`livre`, `dvd`, `cd`) alors qu'une classe doit commencer par une majuscule (`Livre`, `Dvd`, `Cd`).
- **Répétition de code** : les classes `livre`, `dvd` et `cd` partageaient toutes les mêmes attributs (`name`, `dateEmprunt`, `disponible`, `emprunteur`), recopiés intégralement dans chacune.

### Correctifs apportés

J'ai appliqué le principe d'**héritage** de la programmation orientée objet : une classe mère abstraite `Media` regroupe les attributs communs à tous les supports empruntables (nom, date d'emprunt, disponibilité), et les classes `Livre`, `Dvd` et `Cd` héritent de `Media` en n'ajoutant que leur attribut spécifique (`auteur`, `realisateur`, `artiste`).

La classe `JeuDePlateau` n'hérite volontairement pas de `Media` : les jeux de plateau ne sont pas concernés par les emprunts (consultation sur place uniquement), donc les attributs liés à l'emprunt n'ont pas de sens pour eux.

```python
class Media(models.Model):
    nom = models.CharField(max_length=200)
    date_emprunt = models.DateField(null=True, blank=True)
    disponible = models.BooleanField(default=True)

    class Meta:
        abstract = True

class Livre(Media):
    auteur = models.CharField(max_length=200)

class Dvd(Media):
    realisateur = models.CharField(max_length=200)

class Cd(Media):
    artiste = models.CharField(max_length=200)

class JeuDePlateau(models.Model):
    nom = models.CharField(max_length=200)
    createur = models.CharField(max_length=200)
```

---

## 2. Mise en place des fonctionnalités demandées

Le projet a été transformé en application web Django, structurée en deux applications distinctes :

- **`bibliothecaire`** : réservée aux bibliothécaires, regroupe la gestion des membres, des médias et des emprunts.
- **`membre`** : accessible au public, permet uniquement la consultation de la liste des médias.

Pour chaque application, j'ai respecté l'architecture standard de Django :
- `models.py` : définition des classes représentant les données (Media, Livre, Dvd, Cd, JeuDePlateau, Membre, Emprunt).
- `views.py` : logique métier (récupération des données, vérification des contraintes, enregistrement).
- `urls.py` : routage des adresses web vers les vues correspondantes.
- `templates/` : pages HTML affichant les données aux utilisateurs.

### Fonctionnalités de l'application bibliothécaire

| Fonctionnalité | Implémentation |
|---|---|
| Créer un membre | Formulaire `MembreForm` (ModelForm) + vue `creer_membre` |
| Afficher la liste des membres | Vue `liste_membres` |
| Mettre à jour un membre | Vue `modifier_membre`, formulaire pré-rempli avec `instance=membre` |
| Supprimer un membre | Vue `supprimer_membre` |
| Afficher la liste des médias | Vue `liste_medias` (regroupe livres, dvds, cds, jeux) |
| Ajouter un média | Quatre formulaires dédiés (Livre, Dvd, Cd, JeuDePlateau) |
| Créer un emprunt | Vue `creer_emprunt` avec vérification des contraintes métier |
| Rentrer un emprunt | Vue `rentrer_emprunt` |

### Fonctionnalités de l'application membre

- Consultation de la liste complète des médias, en lecture seule, via la vue `liste_medias_membre` qui réutilise directement les modèles définis dans `bibliothecaire` (pas de duplication de code).

### Contraintes métier implémentées

Les règles de gestion suivantes ont été codées dans la vue `creer_emprunt` et `rentrer_emprunt` :

- **Maximum 3 emprunts simultanés par membre** : avant de valider un nouvel emprunt, le nombre d'emprunts non rendus du membre est compté (`Emprunt.objects.filter(membre=membre, rendu=False).count()`). Si ce nombre atteint 3, l'emprunt est refusé.
- **Retour au bout d'une semaine** : la date de retour est calculée automatiquement à la création de l'emprunt (`date_emprunt + 7 jours`), sans intervention de l'utilisateur.
- **Blocage en cas de retard** : lors du retour d'un emprunt, si la date du jour dépasse la date de retour prévue, le membre est automatiquement marqué comme bloqué (`membre.bloque = True`), ce qui l'empêche d'emprunter à nouveau.
- **Jeux de plateau non empruntables** : ils ne sont pas liés au modèle `Emprunt` et n'apparaissent pas dans le formulaire de création d'emprunt.

---

## 3. Stratégie de tests

J'ai utilisé le module `django.test.TestCase`, qui crée automatiquement une base de données de test isolée pour chaque exécution, sans impacter les données réelles.

Au moins un test a été écrit par fonctionnalité clé, avec un accent particulier sur les **contraintes métier**, car ce sont les règles les plus à risque d'erreur :

- `test_creer_membre` : vérifie qu'un membre est correctement créé avec les bonnes valeurs.
- `test_membre_bloque_ne_peut_pas_emprunter` : vérifie que le statut "bloqué" d'un membre est bien pris en compte.
- `test_max_3_emprunts` : vérifie qu'un membre peut avoir jusqu'à 3 emprunts en cours.
- `test_emprunt_en_retard_bloque_membre` : vérifie que le mécanisme de blocage automatique se déclenche bien en cas de retard.
- `test_creer_livre`, `test_creer_dvd`, `test_creer_cd`, `test_creer_jeu` : vérifient la création de chaque type de média.

Tous les tests sont exécutables avec une seule commande :

```bash
python manage.py test
```

Ils passent tous avec succès (`OK`) au moment de la rédaction de ce rapport.

---

## 4. Base de données et données de test

La persistance des données est assurée par **SQLite**, la base de données livrée par défaut avec Django — adaptée à ce projet car elle ne nécessite aucune installation ni configuration supplémentaire, ce qui facilite l'exécution du projet sur n'importe quelle machine.

Le fichier `db.sqlite3` est inclus dans le repository GitHub et contient déjà des données de test (membres, livres, dvds, cds, jeux de plateau, emprunts), créées via l'interface d'administration Django. Cela permet à la personne qui évalue le projet de tester immédiatement toutes les fonctionnalités sans avoir à ressaisir manuellement du contenu.

Un compte administrateur est également fourni pour accéder à l'interface d'administration Django (`/admin`) :

- **Identifiant :** `adel31`
- **Mot de passe :** `Admin1234`

L'accès sécurisé à la base de données est géré nativement par Django : la connexion à la base ainsi que l'authentification administrateur passent par le système d'authentification intégré de Django (mots de passe hashés, jamais stockés en clair).

---

## 5. Instructions d'exécution (sans prérequis)

Ces instructions permettent d'exécuter le projet sur n'importe quelle machine disposant de Python.

### Prérequis minimal
- Python 3.10 ou supérieur installé sur la machine.

### Étapes

1. **Cloner le repository**
   ```bash
   git clone https://github.com/AdelC57/mediatheque.git
   cd mediatheque
   ```

2. **Créer un environnement virtuel**
   ```bash
   python -m venv .venv
   ```
   Puis l'activer :
   - Sur Mac/Linux : `source .venv/bin/activate`
   - Sur Windows : `.venv\Scripts\activate`

3. **Installer les dépendances**
   ```bash
   pip install -r requirements.txt
   ```

4. **Lancer le serveur**
   ```bash
   python manage.py runserver
   ```

5. **Accéder à l'application** dans un navigateur :
   - Application bibliothécaire : http://127.0.0.1:8000/bibliothecaire/medias/
   - Application membre : http://127.0.0.1:8000/membre/medias/
   - Interface d'administration : http://127.0.0.1:8000/admin

### Lancer les tests

```bash
python manage.py test
```

---

## 6. Conclusion

Ce projet m'a permis de mettre en pratique la programmation orientée objet (notamment l'héritage), de découvrir et utiliser le framework Django (modèles, vues, templates, formulaires, interface d'administration), d'implémenter des règles métier dans un style défensif (vérification des conditions avant toute action en base de données), et d'écrire des tests automatisés pour fiabiliser le code. Le code source corrigé, complété et testé est disponible dans son intégralité sur le repository GitHub indiqué en en-tête de ce rapport.
