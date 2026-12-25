from django.db.models import Prefetch, Q
from rest_framework.viewsets import ReadOnlyModelViewSet

from .models import Offer, Product
from .serializers import ProductSerializer, SearchParamsSerializer


class ProductViewSet(ReadOnlyModelViewSet):
    serializer_class = ProductSerializer

    def get_queryset(self):
        offers = Offer.objects.select_related("shop")
        queryset = Product.objects.prefetch_related(
            "categories", Prefetch("offers", queryset=offers)
        )
        if self.action != "list":
            return queryset

        params = SearchParamsSerializer(data=self.request.query_params)
        params.is_valid(raise_exception=True)
        query = params.validated_data["q"]
        max_price = params.validated_data.get("max_price")

        queryset = queryset.filter(
            Q(name__icontains=query)
            | Q(brand__icontains=query)
            | Q(categories__name__icontains=query)
        )
        if max_price is not None:
            queryset = queryset.filter(offers__price__lte=max_price)

        return queryset.distinct()

# prefetch_related and select_related solves N+1 problem!!!