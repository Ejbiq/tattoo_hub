from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        BEGINNER = "beginner", "Beginner"
        TATTOO_ARTIST = "tattoo_artist", "Tattoo Artist"

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.BEGINNER,
    )

    is_verified = models.BooleanField(default=False)

    @property
    def is_verified_artist(self):
        return self.role == self.Role.TATTOO_ARTIST and self.is_verified
