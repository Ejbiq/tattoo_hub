from rest_framework import serializers
from .models import Advice

class AdviceRequestSerializer(serializers.Serializer):
    query = serializers.CharField(min_length=2, max_length=100)
    budget = serializers.DecimalField(
        max_digits=10, decimal_places=2, min_value=1
    )

class AdviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Advice
        fields = ["id", "query", "budget", "status", "results", "created_at"]