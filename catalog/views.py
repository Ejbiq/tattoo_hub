from django.db.models import Prefetch, Q
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import ReadOnlyModelViewSet

from .models import Offer, Product
from .serializers import OfferSerializer, ProductSerializer, SearchParamsSerializer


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

    @action(detail=True)
    def comparison(self, request, pk=None):
        product = self.get_object()
        # Offers are already ordered by price
        offers = [o for o in product.offers.all() if o.is_available]
        if not offers:
            return Response({"detail": "No available offers."}, status=404)
        return Response(
            {
                "product": product.name,
                "lowest_price": str(offers[0].price),
                "price_difference": str(offers[-1].price - offers[0].price),
                "offers": OfferSerializer(offers, many=True).data,
            }
        )
