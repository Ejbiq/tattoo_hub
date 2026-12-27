from rest_framework.generics import RetrieveAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Advice
from .serializers import AdviceRequestSerializer, AdviceSerializer
from .tasks import generate_advice


class AdviceView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = AdviceRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        advice = Advice.objects.create(
            user=request.user, **serializer.validated_data
        )
        generate_advice.delay(advice.id)
        return Response(AdviceSerializer(advice).data, status=202)


class AdviceDetailView(RetrieveAPIView):
    serializer_class = AdviceSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Users can only see their own requests
        return Advice.objects.filter(user=self.request.user)