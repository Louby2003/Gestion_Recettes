from django.db import models


class Category(models.Model):
    nom = models.CharField("Nom", max_length=100)

    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"

    def __str__(self):
        return self.nom


class Recette(models.Model):

    DIFFICULTE = [
        ("Facile", "Facile"),
        ("Moyen", "Moyen"),
        ("Difficile", "Difficile"),
    ]

    titre = models.CharField("Titre", max_length=200)
    description = models.TextField("Description")
    categorie = models.ForeignKey(Category, on_delete=models.CASCADE)
    temps_preparation = models.PositiveIntegerField("Temps de préparation (minutes)")
    difficulte = models.CharField(max_length=20, choices=DIFFICULTE, default="Facile")
    ingredients = models.TextField("Ingrédients")
    image = models.ImageField(upload_to="recettes/")
    date_creation = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date_creation']
        verbose_name = "Recette"
        verbose_name_plural = "Recettes"

    def __str__(self):
        return self.titre