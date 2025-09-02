from django.contrib import admin
from django.urls import path 
from . import views 

urlpatterns = [
    path('liste/', views.liste_employes , name="liste_employes"),
    path('ajouter/', views.ajouterEmploye , name="ajouterEmploye"),
    path('modifier/<int:id>/', views.modifierEmploye , name="modifierEmploye"),
    path('supprimer/<int:id>/', views.supprimerEmploye , name="supprimerEmploye"),

]
