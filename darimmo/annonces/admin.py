from django.contrib import admin
from .models import Annonce, Profil

@admin.register(Annonce)
class AnnonceAdmin(admin.ModelAdmin):
    list_display = ('titre','type_bien','ville','prix_formate','disponible','date_ajout')
    list_filter = ('type_bien','ville','disponible')
    list_editable = ('disponible',)

@admin.register(Profil)
class ProfilAdmin(admin.ModelAdmin):
    list_display = ('user','telephone','ville')
