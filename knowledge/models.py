from django.db import models


class NamedEntry(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        abstract = True
        ordering = ["name"]

    def __str__(self):
        return self.name


class Style(NamedEntry):
    pass


class NeedleType(NamedEntry):
    code = models.CharField(max_length=10, blank=True)


class Artist(NamedEntry):
    instagram_url = models.URLField(blank=True)
    photo = models.ImageField(upload_to="artists/", blank=True)
    styles = models.ManyToManyField(Style, related_name="artists", blank=True)
    products = models.ManyToManyField(
        "catalog.Product", related_name="artists", blank=True
    )


class StylePhoto(models.Model):
    style = models.ForeignKey(Style, on_delete=models.CASCADE, related_name="photos")
    artist = models.ForeignKey(Artist, on_delete=models.SET_NULL, null=True, blank=True)
    image = models.ImageField(upload_to="styles/")

    def __str__(self):
        return f"Photo of {self.style}"
