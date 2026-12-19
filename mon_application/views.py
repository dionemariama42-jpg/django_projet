from django.shortcuts import render, get_object_or_404,redirect
from .models import Etablissement
from .forms import EtablissementForm ,EtablissemenModeltForm
import json
from django.core.serializers import serialize
from django.http import HttpResponse,JsonResponse
from .models import Commune, Etablissement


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

def map(request):
    return render(request, 'map.html', {
        'nb_etablissements': Etablissement.objects.count(),
        'nb_communes': Commune.objects.count(),
    })

'''def communes_geojson(request):
    qs = Commune.objects.filter(poly__isnull=False)
    data = serialize('geojson', qs, geometry_field='poly', fields=('nom',))
    return HttpResponse(data, content_type='application/json')

def etablissements_geojson(request):
    qs = Etablissement.objects.select_related('Categorie', 'commune').filter(geom__isnull=False)
    features = [
        {
            'type': 'Feature',
            'geometry': json.loads(e.geom.geojson),
            'properties': {
                'id': e.pk,
                'nom': e.nom,
                'categorie': e.Categorie.nom if e.Categorie else '',
                'commune': e.commune.nom if e.commune else '',
            },
        }
        for e in qs
    ]
    return HttpResponse(json.dumps({'type': 'FeatureCollection', 'features': features}), content_type='application/json')'''


def geojson_data(request):
    geojson ={
        "type": "FeatureCollection",
        "features": []

    }
    etablissements = Etablissement.objects.select_related('Categorie').all()

    for eta in etablissements:
        geojson["features"].append({
            "type": "Feature",
            "properties": {
                "nom": eta.nom,
                "categorie_nom": eta.Categorie.nom,
            },
            "geometry":{
                
                "type": "Point",
                "coordinates": [
                    eta.geom.x,
                    eta.geom.y,
                ]
            }
            })
    return JsonResponse(geojson,json_dumps_params={
    "ensure_ascii":False
    })
def carte(request):
    return render(request,"map.html")