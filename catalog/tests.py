from rest_framework import status
from rest_framework.test import APITestCase

from .models import Product


class ProductSearchTests(APITestCase):
    def setUp(self):
        Product.objects.create(name="InkTrox Black 500 g")

    def test_search_returns_matching_product(self):
        response = self.client.get("/api/products/", {"q": "black"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)

    def test_too_short_query_is_rejected(self):
        response = self.client.get("/api/products/", {"q": "a"})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_missing_product_returns_404(self):
        response = self.client.get("/api/products/999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)