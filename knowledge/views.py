from rest_framework.viewsets import ModelViewSet

from .models import Artist, NeedleType, Style
from .permissions import IsArtistOrReadOnly
from .serializers import ArtistSerializer, NeedleTypeSerializer, StyleSerializer


class StyleViewSet(ModelViewSet):
    queryset = Style.objects.prefetch_related("photos", "artists")
    serializer_class = StyleSerializer
    permission_classes = [IsArtistOrReadOnly]


class NeedleTypeViewSet(ModelViewSet):
    queryset = NeedleType.objects.all()
    serializer_class = NeedleTypeSerializer
    permission_classes = [IsArtistOrReadOnly]


class ArtistViewSet(ModelViewSet):
    queryset = Artist.objects.prefetch_related("styles", "products")
    serializer_class = ArtistSerializer
    permission_classes = [IsArtistOrReadOnly]
