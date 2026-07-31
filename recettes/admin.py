from django.contrib import admin
from .models import Category, Recette


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        'nom',
    )

    search_fields = (
        'nom',
    )


@admin.register(Recette)
class RecetteAdmin(admin.ModelAdmin):

    list_display = (
        'titre',
        'categorie',
        'temps_preparation',
        'date_creation',
    )

    list_filter = (
        'categorie',
        'date_creation',
    )

    search_fields = (
        'titre',
        'ingredients',
    )

    readonly_fields = (
        'date_creation',
    )