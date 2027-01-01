from rest_framework import serializers

from .models import Artist, NeedleType, Style, StylePhoto


class StylePhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = StylePhoto
        fields = ["id", "image", "artist"]


class StyleSerializer(serializers.ModelSerializer):
    photos = StylePhotoSerializer(many=True, read_only=True)

    class Meta:
        model = Style
        fields = ["id", "name", "description", "photos", "artists"]
        read_only_fields = ["artists"]


class NeedleTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = NeedleType
        fields = "__all__"


class ArtistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artist
        fields = "__all__"
