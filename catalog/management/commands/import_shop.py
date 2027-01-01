import time

import requests
from django.core.management.base import BaseCommand

from catalog.models import Category, Offer
from catalog.scrapers import SCRAPERS
from catalog.services import save_product


class Command(BaseCommand):
    help = "Import all products from a shop."

    def add_arguments(self, parser):
        parser.add_argument("shop", choices=SCRAPERS)
        parser.add_argument("--max-pages", type=int, default=100)
        parser.add_argument("--limit", type=int)
        parser.add_argument("--skip-existing", action="store_true")

    def handle(self, *args, **options):
        scraper = SCRAPERS[options["shop"]]()
        product_categories = {}

        # Step 1: collect product links
        for name, path in scraper.categories.items():
            try:
                links = scraper.get_all_product_links(
                    f"{scraper.base_url}{path}", options["max_pages"]
                )
            except (ValueError, requests.RequestException) as error:
                self.stderr.write(f"Category {name} failed: {error}")
                continue
            self.stdout.write(f"{name or 'Sitemap'}: {len(links)} products")
            for link in links:
                product_categories.setdefault(link, []).append(name)

        if options["limit"]:
            product_categories = dict(
                list(product_categories.items())[: options["limit"]]
            )

        # Step 2: scrape every product only once
        total = len(product_categories)
        for number, (link, names) in enumerate(product_categories.items(), 1):
            offer = Offer.objects.filter(url=link).first()
            if offer and options["skip_existing"]:
                product = offer.product
            else:
                time.sleep(2)
                try:
                    data = scraper.scrape_product(link)
                    product = save_product(link, data, scraper.shop_name)
                except (ValueError, requests.RequestException) as error:
                    self.stderr.write(f"Skipped {link}: {error}")
                    continue

            for name in names:
                if name:
                    category, _ = Category.objects.get_or_create(name=name)
                    product.categories.add(category)
            self.stdout.write(f"[{number}/{total}] {product.name}")
