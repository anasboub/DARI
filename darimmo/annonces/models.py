from django.db import models
from django.contrib.auth.models import User

TYPE_CHOICES = [
    ('villa','Villa'),('appartement','Appartement'),('riad','Riad'),
    ('maison','Maison'),('terrain','Terrain'),('bureau','Bureau'),('local','Local Commercial'),
]

class Profil(models.Model):
    user      = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profil')
    telephone = models.CharField(max_length=20, blank=True)
    ville     = models.CharField(max_length=100, blank=True)
    def __str__(self): return f"Profil de {self.user.username}"

class Annonce(models.Model):
    titre       = models.CharField(max_length=200)
    type_bien   = models.CharField(max_length=20, choices=TYPE_CHOICES)
    prix        = models.DecimalField(max_digits=12, decimal_places=0)
    ville       = models.CharField(max_length=100)
    quartier    = models.CharField(max_length=150, blank=True)
    superficie  = models.PositiveIntegerField(null=True, blank=True)
    chambres    = models.PositiveIntegerField(null=True, blank=True)
    salles_bain = models.PositiveIntegerField(null=True, blank=True)
    description = models.TextField(blank=True)
    photo       = models.FileField(upload_to='photos/', blank=True, null=True)
    telephone   = models.CharField(max_length=20)
    vendeur     = models.CharField(max_length=100)
    date_ajout  = models.DateTimeField(auto_now_add=True)
    disponible  = models.BooleanField(default=True)
    class Meta: ordering = ['-date_ajout']
    def __str__(self): return f"{self.titre} — {self.ville}"
    def prix_formate(self): return f"{int(self.prix):,}".replace(',', ' ') + " MAD"
