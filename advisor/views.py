import requests
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import AdviceRequestSerializer
from .services import recommend


class AdviceView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = AdviceRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            results = recommend(
                **serializer.validated_data, role=request.user.role
            )
        except (requests.RequestException, ValueError, KeyError):
            return Response({"detail": "AI model is unavailable."}, status=503)
        return Response({
            "recommendations": results,
            "disclaimer": "Podpowiedź AI. Sprawdź opis produktu w sklepie.",
        })