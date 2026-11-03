from rest_framework.test import APITestCase

from api.models import Producteur, Livraison


class ProducteursApiTest(APITestCase):

    # La creation d'un producteur
    def setUp(self):
        self.producteur = Producteur.objects.create(
            nom="Karim",
            village="Ganzourgou"
        )
    # Test d'intégration 
    def test_liste_producteurs(self):
        # Verifie que la route GET /api/producteurs répond
        response = self.client.get("/api/producteurs")
        # Verifier si cela renvoie le code 200
        self.assertEqual(response.status_code, 200)

    def test_detail_producteur(self):
        # Cela c'est pour vérifier si on peut récuperer un produit par un identifiant
        response = self.client.get(
            f"/api/producteurs/{self.producteur.id}"
        )
        # Cela doit renvoyer le code 200
        self.assertEqual(response.status_code, 200)
        # C'est pour vérifier que le nom obtenue correspond à karim (le nom créer)
        self.assertEqual(
            response.data["nom"],
            "Karim"
        )

    def test_producteur_introuvable(self):
        # Cela c'est pour vérifier si le producteur est présent ou pas
        response = self.client.get(
            "/api/producteurs/999"
        )
       # Etant absent alors cela sera le code 404
        self.assertEqual(
            response.status_code,
            404
        )

    def test_creation_producteur(self):

        response = self.client.post(
            "/api/producteurs",
            {
                "nom": "Aziz",
                "village": "Banfora"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            201
        )

        self.assertEqual(
            Producteur.objects.count(),
            2
        )

    def test_creation_producteur_invalide(self):

        response = self.client.post(
            "/api/producteurs",
            {},
            format="json"
        )

        self.assertEqual(
            response.status_code,
            422
        )

    def test_modification_producteur(self):

        response = self.client.put(
            f"/api/producteurs/{self.producteur.id}",
            {
                "nom": "Moussa",
                "village": "Bobo"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            200
        )

        self.producteur.refresh_from_db()

        self.assertEqual(
            self.producteur.nom,
            "Moussa"
        )

    def test_suppression_producteur(self):

        response = self.client.delete(
            f"/api/producteurs/{self.producteur.id}"
        )

        self.assertEqual(
            response.status_code,
            204
        )

        self.assertFalse(
            Producteur.objects.filter(
                id=self.producteur.id
            ).exists()
        )

    def test_stock_producteur(self):

        Livraison.objects.create(
            producteur=self.producteur,
            variete="Kent",
            poids_kg=100,
            sens="entree"
        )

        response = self.client.get(
            f"/api/producteurs/{self.producteur.id}/stock"
        )

        self.assertEqual(
            response.status_code,
            200
        )

        self.assertEqual(
            response.data["stock_kg"],
            100
        )

    def test_stock_producteur_introuvable(self):

        response = self.client.get(
            "/api/producteurs/999/stock"
        )

        self.assertEqual(
            response.status_code,
            404
        )

    def test_suppression_producteur_avec_livraisons(self):

        Livraison.objects.create(
            producteur=self.producteur,
            variete="Kent",
            poids_kg=100,
            sens="entree"
        )

        response = self.client.delete(
            f"/api/producteurs/{self.producteur.id}"
        )

        self.assertEqual(
            response.status_code,
            409
        )