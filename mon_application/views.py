from django.shortcuts import render, get_object_or_404,redirect
from .models import Etablissement
from .forms import EtablissementForm ,EtablissemenModeltForm

def etablissement_list(request):
    etablissements = Etablissement.objects.all()
    return render(request, 'etablissement_list.html', {'etablissements': etablissements})


def detail_etablissement(request, id):
    etablissement = get_object_or_404(Etablissement, id=id)
    context = {
        'etablissement': etablissement
    }
    return render(request, 'detail_etablissement.html', context)

def home(request):
    return render(request, 'home.html')

'''def creer_etablissement(request):
    if request.method == 'POST':
        form = EtablissementForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('etablissement_list')
    else:
        form = EtablissementForm()

    return render(request, 'creer_etablissement.html', {'form': form})'''

def creer_etablissement(request):
    if request.method == 'POST':
        form = EtablissemenModeltForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('etablissement_list')
    else:
        form = EtablissemenModeltForm()

    return render(request, 'creer_etablissement.html', {'form': form})