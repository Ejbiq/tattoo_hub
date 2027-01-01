import csv

from django.core.management.base import BaseCommand

from catalog.models import Offer


class Command(BaseCommand):
    help = "Export all offers to a CSV file."

    def handle(self, *args, **options):
        offers = Offer.objects.select_related("product", "shop").order_by(
            "product__name"
        )
        with open("products.csv", "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file, delimiter=";")
            writer.writerow(["product_id", "name", "brand", "shop", "price", "url"])
            for offer in offers:
                product = offer.product
                writer.writerow(
                    [
                        product.id,
                        product.name,
                        product.brand,
                        offer.shop.name,
                        offer.price,
                        offer.url,
                    ]
                )
        self.stdout.write(self.style.SUCCESS(f"Exported: {offers.count()}"))
