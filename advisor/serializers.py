from rest_framework import serializers


class AdviceRequestSerializer(serializers.Serializer):
    query = serializers.CharField(min_length=2, max_length=100)
    budget = serializers.DecimalField(
        max_digits=10, decimal_places=2, min_value=1
    )