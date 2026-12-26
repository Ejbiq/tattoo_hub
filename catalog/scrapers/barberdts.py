from xml.etree import ElementTree

import requests

from .base import HEADERS, USER_AGENT, PrestaShopScraper

SITEMAP_NAMESPACE = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}


class BarberDtsScraper(PrestaShopScraper):
    shop_name = "Barber DTS"
    base_url = "https://www.barberdts.com/pl/"
    links_selector = "a.product-item-link"
    categories = {None: "sitemap.xml"}  # The sitemap has no category names

    def get_all_product_links(self, sitemap_url, max_pages=100):
        if not self.robots.can_fetch(sitemap_url, USER_AGENT):
            raise ValueError("robots.txt does not allow the sitemap.")
        response = requests.get(sitemap_url, headers=HEADERS, timeout=60)
        response.raise_for_status()
        root = ElementTree.fromstring(response.content)

        links = []
        for item in root.findall("s:url", SITEMAP_NAMESPACE):
            priority = item.findtext("s:priority", namespaces=SITEMAP_NAMESPACE)
            link = item.findtext("s:loc", namespaces=SITEMAP_NAMESPACE)
            # Products have priority 1.0, homepage also so this fixes the problem
            if priority == "1.0" and link != self.base_url:
                links.append(link)
        return links

    def get_availability(self, soup):
        text = " ".join(soup.get_text(" ").split())
        return "Dostępność: W magazynie" in text