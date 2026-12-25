import requests
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from catalog.models import Offer, Product, Shop
from catalog.scrapers.kwadron import scrape_product


class Command(BaseCommand):
    help = "Scrape a single product from Kwadron website."

    def add_arguments(self, parser):
        parser.add_argument("url")

    def handle(self, *args, **options):
        url = options["url"]
        try:
            data = scrape_product(url)
        except (ValueError, requests.RequestException) as error:
            raise CommandError(error)

        price = data.pop("price")
        is_available = data.pop("is_available")

        with transaction.atomic():
            offer = Offer.objects.filter(url=url).first()
            if offer:
                product = offer.product
                for field, value in data.items():
                    setattr(product, field, value)
                product.save()
            else:
                product = Product.objects.create(**data)

            Offer.objects.update_or_create(
                url=url,
                defaults={
                    "product": product,
                    "shop": Shop.objects.get(name="Kwadron"),
                    "price": price,
                    "is_available": is_available,
                },
            )

        self.stdout.write(self.style.SUCCESS(f"Saved: {product.name}, {price} PLN"))