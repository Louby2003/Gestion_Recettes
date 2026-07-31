from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('detail/<int:id>/', views.detail, name='detail'),

    path('apropos/', views.apropos, name='apropos'),
    path('contact/', views.contact, name='contact'),
]