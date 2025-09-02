from django.contrib import admin
from django.urls import path
from auth_app import views
urlpatterns = [
    path('',views.inscription, name='inscription'),
    path('connexion/',views.connexion, name='connexion'),
    path('deconnexion/', views.deconnexion, name='deconnexion'),
]
