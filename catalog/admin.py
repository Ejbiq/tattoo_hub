from django.contrib import admin
from django.db.models import Count, F, Max, Min, Q

from .models import Category, Offer, Product, Shop

admin.site.register(Shop)
admin.site.register(Category)


class OfferInline(admin.TabularInline):
    model = Offer
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["name", "brand", "shops", "lowest_price", "difference"]
    list_filter = ["offers__shop"]
    search_fields = ["name", "brand"]
    filter_horizontal = ["categories"]
    inlines = [OfferInline]

    def get_queryset(self, request):
        available = Q(offers__is_available=True)
        return (
            super()
            .get_queryset(request)
            .annotate(
                shop_count=Count("offers__shop", distinct=True),
                min_price=Min("offers__price", filter=available),
                price_gap=Max("offers__price", filter=available) - F("min_price"),
            )
        )

    @admin.display(description="Shops", ordering="shop_count")
    def shops(self, obj):
        return obj.shop_count

    @admin.display(description="Lowest price", ordering="min_price")
    def lowest_price(self, obj):
        return obj.min_price

    @admin.display(description="Difference", ordering="price_gap")
    def difference(self, obj):
        return obj.price_gap
