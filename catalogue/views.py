from django.shortcuts import render
from django.http import HttpResponse 
# Create your views here.

# Une vue = une fonction Python. Django l'appelle à 
# chaque visite de l'URL associée, et lui passe request : 
# la requête envoyée par le navigateur. 
def accueil(request): 
    # Le contexte : les données envoyées au template. 
    # Chaque clé devient une variable du template. 
    contexte = {"nom_site": "Bibliothèque", "nombre_livres": 42} 
    # render() = template + contexte → page HTML. Le chemin 
    # se lit à partir des dossiers templates/ 
    return render(request, "catalogue/accueil.html", contexte)

def a_propos(request): 
    return render(request, "catalogue/a_propos.html")