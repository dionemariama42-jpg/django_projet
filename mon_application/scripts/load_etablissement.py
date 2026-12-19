from mon_application.models import Commune, Commune, Etablissement,Categorie
from django.contrib.gis.utils import LayerMapping
from pathlib import Path

layer_mapping = {
    "nom": "DESIGNATIO",
    "Categorie": {"nom": "DESCRIPTIF"},
    "geom": "POINT",
    "commune": {"nom": "CCRCA"},
   }
sante_shp  = Path(__file__).parent / 'data' / 'Sante_thies' / 'Sante_thies.shp'
def run():

  #Creer les categories d'etablissements si elles n'existent pas
    categories = ['Hôpital privé','Hôpital public','Centre de santé','Centre médico social','Poste de santé']
    for category in categories:
        Categorie.objects.get_or_create(nom=category) 
        #Charger les donnees des etablissements avec leur categorie
        print('Chargement des etablissements de sante...')
Commune.objects.filter(nom='TASSETTE').update(nom='TASSETE')
Commune.objects.filter(nom='KEUR MOUSSEU (KEUR MOUSSA)').update(nom='KEUR MOUSSA')
LayerMapping(Etablissement, sante_shp, layer_mapping, transform=True).save(strict=False, verbose=1)