from django.urls import path
from . import views

urlpatterns = [
    path('medias/', views.liste_medias, name='liste_medias'),
    path('membres/creer/', views.creer_membre, name='creer_membre'),
    path('membres/', views.liste_membres, name='liste_membres'),
    path('membres/<int:id>/modifier/', views.modifier_membre, name='modifier_membre'),
    path('membres/<int:id>/supprimer/', views.supprimer_membre, name='supprimer_membre'),
    path('emprunts/creer/', views.creer_emprunt, name='creer_emprunt'),
    path('medias/ajouter/livre/', views.ajouter_livre, name='ajouter_livre'),
    path('medias/ajouter/dvd/', views.ajouter_dvd, name='ajouter_dvd'),
    path('medias/ajouter/cd/', views.ajouter_cd, name='ajouter_cd'),
    path('medias/ajouter/jeu/', views.ajouter_jeu, name='ajouter_jeu'),
    path('emprunts/<int:id>/rentrer/', views.rentrer_emprunt, name='rentrer_emprunt'),
    path('emprunts/', views.liste_emprunts, name='liste_emprunts'),
]