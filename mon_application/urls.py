from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('etablissement/', views.etablissement_list, name='etablissement_list'),
    path('etablissement/<int:id>/', views.detail_etablissement, name='detail_etablissement'),
    path('etablissement/creer/', views.creer_etablissement, name='creer_etablissement'),
    path('map/', views.map, name='map'),
    path('api/communes.geojson', views.communes_geojson_data, name='communes_geojson'),
    path('api/etablissements.geojson', views.geojson_data, name='etablissements_geojson'),
]