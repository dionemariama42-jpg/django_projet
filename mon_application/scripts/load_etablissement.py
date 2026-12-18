from mon_application_models import Etablissement,Categorie
from django.contrib.gis.utils import LayerMapping
from pathlib import Path

layer_mapping = {
    "nom":"DESIGNATIO",
    "Categorie":{"nom": "DESCRIPTIF"},
    "geom": "POINT",
    "commune": {"nom":"CCRCA"},
}
sante_shp = Path(__file__).parent/'data'/ 'Sante_thies'/ 'sante_thies.shp'
def run():

    Categories = ['Hôpital privé','Hôpital public','Centre de santé']
    for category in Categories:
        Categorie.objects.get_or_create(nom=category)

    print('Chargement des etablissements de santé')
    LayerMapping(Etablissement,sante_shp,layer_mapping,transform=True)