from rest_framework import serializers

from .models import Offer, Product


class OfferSerializer(serializers.ModelSerializer):
    shop = serializers.StringRelatedField()

    class Meta:
        model = Offer
        fields = ["shop", "price", "is_available", "url", "updated_at", "image_url"]


class ProductSerializer(serializers.ModelSerializer):
    offers = OfferSerializer(many=True, read_only=True)
    categories = serializers.StringRelatedField(many=True)

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "brand",
            "description",
            "specifications",
            "categories",
            "offers",
        ]


class SearchParamsSerializer(serializers.Serializer):
    q = serializers.CharField(min_length=2, max_length=100)
    max_price = serializers.DecimalField(
        max_digits=10, decimal_places=2, min_value=0, required=False
    )
    shop = serializers.CharField(max_length=100, required=False)
