from django.test import TestCase
from api.models import Producteur, Livraison
from api import services
from api.services import (calculer_stock,
                          enregistrer_livraison,
                          StockInsuffisant,)

class EnregistrerLivraisonTest(TestCase):
   def setUp(self):
      self.producteur = Producteur.objects.create(
         nom="AZIZ", 
         village="Banfora"
      )


   def test_creation_entree(self):
      
      livraison=enregistrer_livraison(
         producteur=self.producteur,
         variete="Kent",
            poids_kg=100,
            sens="entree"
        )
     
      self.assertEqual(
            Livraison.objects.count(),
            1
        )

      self.assertEqual(
            livraison.sens,
            "entree"
        )

   def test_creation_sortie_autorisee(self):

        Livraison.objects.create(
            producteur=self.producteur,
            variete="Kent",
            poids_kg=150,
            sens="entree"
        )

        livraison = enregistrer_livraison(
            producteur=self.producteur,
            variete="Kent",
            poids_kg=50,
            sens="sortie"
        )

        self.assertEqual(
            livraison.sens,
            "sortie"
        )

   def test_stock_insuffisant(self):

        Livraison.objects.create(
            producteur=self.producteur,
            variete="Kent",
            poids_kg=20,
            sens="entree"
        )

        with self.assertRaises(StockInsuffisant):
            enregistrer_livraison(
                producteur=self.producteur,
                variete="Kent",
                poids_kg=50,
                sens="sortie"
            )

   def test_aucune_creation_si_stock_insuffisant(self):

        Livraison.objects.create(
            producteur=self.producteur,
            variete="Kent",
            poids_kg=20,
            sens="entree"
        )

        nb_avant = Livraison.objects.count()

        try:
            enregistrer_livraison(
                producteur=self.producteur,
                variete="Kent",
                poids_kg=50,
                sens="sortie"
            )
        except StockInsuffisant:
            pass

        self.assertEqual(
            Livraison.objects.count(),
            nb_avant
        )