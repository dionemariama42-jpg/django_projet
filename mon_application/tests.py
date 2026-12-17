from django.test import TestCase
from django.urls import reverse

from .models import Categorie, Etablissement


class EtablissementViewsTests(TestCase):
    def setUp(self):
        self.categorie = Categorie.objects.create(nom='École')

    def test_create_page_loads(self):
        response = self.client.get(reverse('creer_etablissement'))

        self.assertEqual(response.status_code, 200)

    def test_create_etablissement(self):
        response = self.client.post(
            reverse('creer_etablissement'),
            {'nom': 'École centrale', 'Categorie': self.categorie.pk},
        )

        self.assertRedirects(response, reverse('etablissement_list'))
        self.assertTrue(
            Etablissement.objects.filter(
                nom='École centrale',
                Categorie=self.categorie,
            ).exists()
        )
