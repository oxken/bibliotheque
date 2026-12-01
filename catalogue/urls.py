from django.urls import path 
from . import views  # « . » = le dossier catalogue/ 
# Espace de noms : les liens s'écriront catalogue:accueil 
app_name = "catalogue" 
urlpatterns = [ 
    # path(adresse, vue à appeler, nom de la route) 
    # "" = la racine du site, http://127.0.0.1:8000/ 
    path("", views.accueil, name="accueil"), 
    path("a-propos/", views.a_propos, name="a_propos"),
]
