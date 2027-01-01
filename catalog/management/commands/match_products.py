from collections import defaultdict

from django.core.management.base import BaseCommand

from catalog.matching import build_match_key
from catalog.models import Product
from catalog.services import merge_products


class Command(BaseCommand):
    help = "Merge the same products from different shops."

    def add_arguments(self, parser):
        parser.add_argument("--apply", action="store_true")

    def handle(self, *args, **options):
        groups = defaultdict(list)
        for product in Product.objects.prefetch_related("offers"):
            groups[build_match_key(product.name)].append(product)

        count = 0
        for products in groups.values():
            shops = [o.shop_id for p in products for o in p.offers.all()]
            # Skip single products and variants from the same shop
            if len(products) < 2 or len(shops) != len(set(shops)):
                continue
            count += 1
            names = " | ".join(p.name for p in products)
            self.stdout.write(f"[{products[0].id}] {names}")
            if options["apply"]:
                merge_products(products)

        self.stdout.write(self.style.SUCCESS(f"Matched groups: {count}"))
