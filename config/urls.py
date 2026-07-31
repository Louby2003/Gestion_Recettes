from django.contrib import admin
from django.urls import path, include

from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [

    # Administration Django
    path("admin/", admin.site.urls),

    # Application recettes
    path("", include("recettes.urls")),

]


# Affichage des fichiers uploadés (images des recettes)
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )