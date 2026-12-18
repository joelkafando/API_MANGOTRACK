from django.test import TestCase
from api.models import Producteur, Livraison
from api import services
from api.services import (calculer_stock,
                          enregistrer_livraison,
                          StockInsuffisant,)

class CalculerStocksTest(TestCase):
    def setUp(self):
     self.producteur = Producteur.objects.create(nom="Karim", village="Ganzourgou")

    def test_Stock_vide(self):
       self.assertEqual(
          services.calculer_stock(self.producteur.id), 0
       )

    def test_Stock_entree(self):
       # Première Livraison qui est de 50
       Livraison.objects.create( producteur=self.producteur,
          variete="kant", 
          poids_kg=50,
          sens="entree"
       )
       # Première Livraison qui est de 100
       Livraison.objects.create( 
                 producteur=self.producteur,
                 variete="kant", 
                 poids_kg=50,
                 sens="entree"
              )
       # Si tout fonctionne correctement alors la calcul_stock devrait donner 100 kg
       self.assertEqual(
          services.calculer_stock(self.producteur.id), 100
       )

    def test_stock_entrees_et_sorties(self):
        Livraison.objects.create(
            producteur=self.producteur,
            variete="Kent",
            poids_kg=100,
            sens="entree"
        )

        Livraison.objects.create(
       
            producteur=self.producteur,
            variete="Kent",
            poids_kg=30,
            sens="sortie"
        )

        self.assertEqual(
            calculer_stock(self.producteur.id),
            70
        )


