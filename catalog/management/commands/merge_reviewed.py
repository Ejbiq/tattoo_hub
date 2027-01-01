import csv

from django.core.management.base import BaseCommand

from catalog.models import Product
from catalog.services import merge_products


class Command(BaseCommand):
    help = "Merge products marked with x in the review file."

    def add_arguments(self, parser):
        parser.add_argument("path")

    def handle(self, *args, **options):
        count = 0
        with open(options["path"], encoding="utf-8-sig", newline="") as file:
            for row in csv.DictReader(file, delimiter=";"):
                if row["merge"].strip().lower() != "x":
                    continue
                ids = row["ids"].split(",")
                products = list(Product.objects.filter(id__in=ids))
                if len(products) > 1:
                    merge_products(products)
                    count += 1
        self.stdout.write(self.style.SUCCESS(f"Merged groups: {count}"))
