from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase


class CommunityTests(APITestCase):
    def test_new_artist_cannot_publish_before_verification(self):
        response = self.client.post("/api/register/", {
            "username": "artist_test",
            "password": "Str0ng-pass-123",
            "role": "tattoo_artist",
        })
        self.assertEqual(response.status_code, 201)
        self.client.force_authenticate(
            get_user_model().objects.get(username="artist")
        )
        response = self.client.post(
            "/api/community/posts/", {"title": "Tip", "content": "Text"}
        )
        self.assertEqual(response.status_code, 403)