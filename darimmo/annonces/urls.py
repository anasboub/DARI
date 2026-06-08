from django.urls import path
from . import views
urlpatterns = [
    path('', views.index, name='index'),
    path('inscription/', views.inscription, name='inscription'),
    path('annonce/<int:pk>/', views.detail, name='detail'),
    path('ajouter/', views.ajouter, name='ajouter'),
    path('modifier/<int:pk>/', views.modifier, name='modifier'),
    path('supprimer/<int:pk>/', views.supprimer, name='supprimer'),
    path('tableau-de-bord/', views.tableau_bord, name='tableau_bord'),
    path('comptes/', views.liste_comptes, name='liste_comptes'),
    path('comptes/supprimer/<int:user_id>/', views.supprimer_compte, name='supprimer_compte'),
]
