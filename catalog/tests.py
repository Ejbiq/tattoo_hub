from rest_framework import status
from rest_framework.test import APITestCase

from bs4 import BeautifulSoup

from django.test import SimpleTestCase

from .models import Product, Offer, Shop
from .scrapers import DziarajScraper, KwadronScraper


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

    def test_words_can_be_in_any_order(self):
        response = self.client.get("/api/products/", {"q": "500 inktrox"})
        self.assertEqual(response.data["count"], 1)

class SpecificationsParserTests(SimpleTestCase):
    def test_reads_names_and_values(self):
        html = (
            '<section class="product-features">'
            "<dl><dt>Kolor</dt><dd>Czarny</dd></dl>"
            "</section>"
        )
        soup = BeautifulSoup(html, "html.parser")
        self.assertEqual(
            KwadronScraper().get_specifications(soup), {"Kolor": "Czarny"}
        )

    def test_reads_dziaraj_specifications(self):
        html = (
            '<ul id="cechy"><li>'
            '<span class="fname">Kolor</span>'
            '<span class="fvalue">czarny</span>'
            "</li></ul>"
        )
        soup = BeautifulSoup(html, "html.parser")
        self.assertEqual(
            DziarajScraper().get_specifications(soup), {"Kolor": "czarny"}
        )

class PriceComparisonTests(APITestCase):
    def test_returns_lowest_price_and_difference(self):
        product = Product.objects.create(name="Black Ink")
        for shop_name, price in [("Kwadron", 50), ("Dziaraj", 40)]:
            Offer.objects.create(
                product=product,
                shop=Shop.objects.get(name=shop_name),
                url=f"https://example.com/{shop_name}",
                price=price,
            )
        response = self.client.get(f"/api/products/{product.id}/comparison/")
        self.assertEqual(response.data["lowest_price"], "40.00")
        self.assertEqual(response.data["price_difference"], "10.00")