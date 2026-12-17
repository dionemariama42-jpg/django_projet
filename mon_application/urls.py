from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('etablissement/', views.etablissement_list, name='etablissement_list'),
    path('etablissement/<int:id>/', views.detail_etablissement, name='detail_etablissement'),
    path('etablissement/creer/', views.creer_etablissement, name='creer_etablissement'),
]