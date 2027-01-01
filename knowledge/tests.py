from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase


class StylePermissionTests(APITestCase):
    url = "/api/knowledge/styles/"

    def create_style_as(self, role):
        user = get_user_model().objects.create_user(
            username=role, role=role, is_verified=True
        )
        self.client.force_authenticate(user)
        return self.client.post(self.url, {"name": "Blackwork"})

    def test_artist_can_add_style(self):
        self.assertEqual(self.create_style_as("tattoo_artist").status_code, 201)

    def test_beginner_cannot_add_style(self):
        self.assertEqual(self.create_style_as("beginner").status_code, 403)
