from django import forms
from django.contrib.auth.models import User
from .models import Annonce

class AnnonceForm(forms.ModelForm):
    class Meta:
        model = Annonce
        fields = ['titre','type_bien','prix','ville','quartier','superficie','chambres','salles_bain','description','photo','telephone','vendeur','disponible']
        widgets = {
            'titre': forms.TextInput(attrs={'placeholder':'Ex: Belle villa avec piscine'}),
            'prix': forms.NumberInput(attrs={'placeholder':'Ex: 1500000'}),
            'ville': forms.TextInput(attrs={'placeholder':'Ex: Marrakech'}),
            'quartier': forms.TextInput(attrs={'placeholder':'Ex: Guéliz'}),
            'superficie': forms.NumberInput(attrs={'placeholder':'Ex: 250'}),
            'chambres': forms.NumberInput(attrs={'placeholder':'Ex: 4'}),
            'salles_bain': forms.NumberInput(attrs={'placeholder':'Ex: 2'}),
            'description': forms.Textarea(attrs={'rows':4,'placeholder':'Décrivez le bien...'}),
            'telephone': forms.TextInput(attrs={'placeholder':'Ex: 0661 23 45 67'}),
            'vendeur': forms.TextInput(attrs={'placeholder':'Ex: Mohammed Alami'}),
        }

class InscriptionForm(forms.Form):
    prenom     = forms.CharField(max_length=50, widget=forms.TextInput(attrs={'placeholder':'Votre prénom'}))
    nom        = forms.CharField(max_length=50, widget=forms.TextInput(attrs={'placeholder':'Votre nom'}))
    email      = forms.EmailField(widget=forms.EmailInput(attrs={'placeholder':'votre@email.com'}))
    telephone  = forms.CharField(max_length=20, required=False, widget=forms.TextInput(attrs={'placeholder':'Ex: 0661 23 45 67'}))
    ville      = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder':'Ex: Casablanca'}))
    identifiant= forms.CharField(max_length=50, widget=forms.TextInput(attrs={'placeholder':'Choisissez un identifiant'}))
    password1  = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder':'Minimum 8 caractères'}), label='Mot de passe')
    password2  = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder':'Répétez le mot de passe'}), label='Confirmer le mot de passe')

    def clean_email(self):
        email = self.cleaned_data['email']
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Cette adresse e-mail est déjà utilisée.")
        return email

    def clean_identifiant(self):
        u = self.cleaned_data['identifiant']
        if User.objects.filter(username=u).exists():
            raise forms.ValidationError("Cet identifiant est déjà pris. Choisissez-en un autre.")
        return u

    def clean(self):
        cleaned = super().clean()
        p1 = cleaned.get('password1')
        p2 = cleaned.get('password2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("Les mots de passe ne correspondent pas.")
        if p1 and len(p1) < 8:
            raise forms.ValidationError("Le mot de passe doit contenir au moins 8 caractères.")
        return cleaned

    def save(self):
        data = self.cleaned_data
        user = User.objects.create_user(
            username=data['identifiant'],
            email=data['email'],
            password=data['password1'],
            first_name=data['prenom'],
            last_name=data['nom'],
        )
        from .models import Profil
        Profil.objects.create(user=user, telephone=data.get('telephone',''), ville=data.get('ville',''))
        return user
