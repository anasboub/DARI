from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q
from .models import Annonce, Profil
from .forms import AnnonceForm, InscriptionForm

def inscription(request):
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'✅ Compte créé ! Connectez-vous avec votre identifiant.')
            return redirect('login')
    else:
        form = InscriptionForm()
    return render(request, 'inscription.html', {'form': form})

def index(request):
    annonces = Annonce.objects.filter(disponible=True)
    q = request.GET.get('q','')
    type_bien = request.GET.get('type','')
    ville = request.GET.get('ville','')
    if q: annonces = annonces.filter(Q(titre__icontains=q)|Q(ville__icontains=q)|Q(quartier__icontains=q))
    if type_bien: annonces = annonces.filter(type_bien=type_bien)
    if ville: annonces = annonces.filter(ville__icontains=ville)
    villes = Annonce.objects.filter(disponible=True).values_list('ville',flat=True).distinct()
    return render(request,'index.html',{'annonces':annonces,'total':Annonce.objects.filter(disponible=True).count(),'villes':villes,'q':q,'type_bien':type_bien,'ville':ville})

def detail(request, pk):
    annonce = get_object_or_404(Annonce, pk=pk)
    similaires = Annonce.objects.filter(ville=annonce.ville, disponible=True).exclude(pk=pk)[:3]
    return render(request,'detail.html',{'annonce':annonce,'similaires':similaires})

@login_required
def ajouter(request):
    if request.method == 'POST':
        form = AnnonceForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request,'Annonce publiée !')
            return redirect('index')
    else:
        form = AnnonceForm()
    return render(request,'ajouter.html',{'form':form,'titre_page':'Ajouter une annonce'})

@login_required
def modifier(request, pk):
    annonce = get_object_or_404(Annonce, pk=pk)
    if request.method == 'POST':
        form = AnnonceForm(request.POST, request.FILES, instance=annonce)
        if form.is_valid():
            form.save()
            messages.success(request,'Annonce modifiée !')
            return redirect('detail',pk=pk)
    else:
        form = AnnonceForm(instance=annonce)
    return render(request,'ajouter.html',{'form':form,'titre_page':"Modifier l'annonce",'annonce':annonce})

@login_required
def supprimer(request, pk):
    annonce = get_object_or_404(Annonce, pk=pk)
    if request.method == 'POST':
        annonce.delete()
        messages.success(request,'Annonce supprimée.')
        return redirect('index')
    return render(request,'supprimer.html',{'annonce':annonce})

@login_required
def tableau_bord(request):
    annonces = Annonce.objects.all()
    return render(request,'tableau_bord.html',{'annonces':annonces,'total':annonces.count(),'dispo':annonces.filter(disponible=True).count(),'vendues':annonces.filter(disponible=False).count()})

@login_required
def liste_comptes(request):
    users = User.objects.all().order_by('-date_joined')
    return render(request,'liste_comptes.html',{'users':users})

@login_required
def supprimer_compte(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    if user == request.user:
        messages.error(request,'Impossible de supprimer votre propre compte.')
        return redirect('liste_comptes')
    if request.method == 'POST':
        nom = user.get_full_name() or user.username
        user.delete()
        messages.success(request,f'Compte « {nom} » supprimé.')
        return redirect('liste_comptes')
    return render(request,'supprimer_compte.html',{'user_obj':user})
