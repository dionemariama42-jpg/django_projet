from django import forms
from .models import Categorie, Etablissement


class EtablissementForm(forms.ModelForm):
    class Meta:
        model = Etablissement
        fields = ['nom', 'Categorie']
        labels = {'Categorie': 'Catégorie'}

class EtablissementForm(forms.Form):
    nom = forms.CharField(max_length=100, label='Nom de l\'établissement')
    Categorie = forms.ModelChoiceField(queryset=Categorie.objects.all(), label='Catégorie')

class EtablissemenModeltForm(forms.ModelForm):
    class Meta:
        model = Etablissement
        fields = ['nom']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de l\'établissement'}),
        }
       