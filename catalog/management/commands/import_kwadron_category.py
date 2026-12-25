import time

import requests
from django.core.management.base import BaseCommand, CommandError

from catalog.scrapers.kwadron import get_product_links, scrape_product
from catalog.services import save_product

DELAY_SECONDS = 2


class Command(BaseCommand):
    help = "Import products from a Kwadron website."

    def add_arguments(self, parser):
        parser.add_argument("url")
        parser.add_argument("--category", required=True)
        parser.add_argument("--limit", type=int, default=10)

    def handle(self, *args, **options):
        if options["limit"] < 1:
            raise CommandError("Limit must be greater than 0.")

        try:
            links = get_product_links(options["url"])
        except (ValueError, requests.RequestException) as error:
            raise CommandError(error)

        if not links:
            raise CommandError("No product links found.")

        for link in links[: options["limit"]]:
            time.sleep(DELAY_SECONDS)  # Do not overload the shop server
            try:
                data = scrape_product(link)
                product = save_product(
                    link, data, "Kwadron", options["category"]
                )
            except (ValueError, requests.RequestException) as error:
                self.stderr.write(f"Skipped {link}: {error}")
                continue
            self.stdout.write(self.style.SUCCESS(f"Saved: {product.name}"))