from unittest.mock import patch

from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

from catalog.models import Offer, Product, Shop

from .tasks import generate_advice


class AdviceTests(APITestCase):
    url = "/api/advisor/"
    data = {"query": "wazelina", "budget": "80"}

    def test_anonymous_user_is_rejected(self):
        response = self.client.post(self.url, self.data)
        self.assertEqual(response.status_code, 403)

    @patch("advisor.services.ask_model")
    def test_made_up_products_are_ignored(self, ask_model):
        product = Product.objects.create(name="Wazelina biała")
        Offer.objects.create(
            product=product,
            shop=Shop.objects.get(name="Kwadron"),
            url="https://example.com/vaseline",
            price=20,
        )
        ask_model.return_value = {
            "recommendations": [
                {"product_id": product.id, "reason": "ok"},
                {"product_id": 999999, "reason": "made up"},
            ]
        }
        self.client.force_authenticate(
            get_user_model().objects.create_user(username="tester")
        )
        with patch("advisor.views.generate_advice.delay") as delay:
            response = self.client.post(self.url, self.data)
        self.assertEqual(response.status_code, 202)

        generate_advice(delay.call_args.args[0])  # Run the task directly
        response = self.client.get(f"{self.url}{response.data['id']}/")
        self.assertEqual(len(response.data["results"]), 1)
