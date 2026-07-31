from django.shortcuts import render, get_object_or_404
from .models import Recette, Category


def accueil(request):

    recettes = Recette.objects.all()
    categories = Category.objects.all()

    recherche = request.GET.get("q")
    categorie = request.GET.get("categorie")

    if recherche:
        recettes = recettes.filter(titre__icontains=recherche)

    if categorie:
        recettes = recettes.filter(categorie_id=categorie)

    context = {
        "recettes": recettes,
        "categories": categories,
        "recherche": recherche,
        "categorie_selectionnee": categorie,
    }

    return render(request, "recettes/accueil.html", context)



def detail(request, id):

    recette = get_object_or_404(Recette, id=id)

    return render(
        request,
        "recettes/detail.html",
        {
            "recette": recette
        }
    )



def apropos(request):

    return render(request, "recettes/apropos.html")



def contact(request):

    return render(request, "recettes/contact.html")