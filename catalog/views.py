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
        shop = params.validated_data.get("shop")

        # Every word of the query must match
        for word in query.split():
            queryset = queryset.filter(
                Q(name__icontains=word)
                | Q(brand__icontains=word)
                | Q(categories__name__icontains=word)
            )

        # One filter() call: the same offer must meet all conditions
        offer_filters = {}
        if max_price is not None:
            offer_filters["offers__price__lte"] = max_price
        if shop:
            offer_filters["offers__shop__name__iexact"] = shop

        return queryset.filter(**offer_filters).distinct()