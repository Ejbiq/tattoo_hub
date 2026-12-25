from django.contrib import admin

from .models import Category, Offer, Product, Shop

admin.site.register(Shop)
admin.site.register(Category)


class OfferInline(admin.TabularInline):
    model = Offer
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["name", "brand"]
    search_fields = ["name", "brand"]
    filter_horizontal = ["categories"]
    inlines = [OfferInline]