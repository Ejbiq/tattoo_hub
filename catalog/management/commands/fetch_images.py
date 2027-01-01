import time

import requests
from django.core.management.base import BaseCommand

from catalog.models import Offer
from catalog.scrapers import SCRAPERS


class Command(BaseCommand):
    help = "Fetch missing product images."

    def add_arguments(self, parser):
        parser.add_argument("--limit", type=int)

    def handle(self, *args, **options):
        scrapers = {cls.shop_name: cls() for cls in SCRAPERS.values()}
        offers = Offer.objects.filter(image_url="").select_related("shop")
        offers = offers.order_by("?")[: options["limit"]]
        total = len(offers)

        for number, offer in enumerate(offers, 1):
            scraper = scrapers[offer.shop.name]
            time.sleep(2)
            try:
                soup = scraper.fetch_soup(offer.url)
            except (ValueError, requests.RequestException) as error:
                self.stderr.write(f"Skipped {offer.url}: {error}")
                continue
            offer.image_url = scraper.get_meta(soup, "og:image")
            offer.save(update_fields=["image_url"])
            status = "saved" if offer.image_url else "no image"
            self.stdout.write(f"[{number}/{total}] {offer.shop.name}: {status}")
