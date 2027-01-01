import gzip
from xml.etree import ElementTree

import requests

from .base import HEADERS, USER_AGENT

NAMESPACE = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}


class SitemapMixin:
    """Get product links from a shop sitemap."""

    product_priority = ""
    categories = {None: "sitemap.xml"}

    def fetch_xml(self, url):
        if not self.robots.can_fetch(url, USER_AGENT):
            raise ValueError("robots.txt does not allow the sitemap.")
        response = requests.get(url, headers=HEADERS, timeout=60)
        response.raise_for_status()
        content = response.content
        if content.startswith(b"\x1f\x8b"):  # Gzip file signature
            content = gzip.decompress(content)
        return ElementTree.fromstring(content)

    def get_all_product_links(self, sitemap_url, max_pages=100):
        root = self.fetch_xml(sitemap_url)
        links = []
        # A sitemap index only points to other sitemap files
        if root.tag.endswith("sitemapindex"):
            for loc in root.findall("s:sitemap/s:loc", NAMESPACE):
                links.extend(self.get_all_product_links(loc.text))
            return links

        for item in root.findall("s:url", NAMESPACE):
            priority = item.findtext("s:priority", namespaces=NAMESPACE)
            link = item.findtext("s:loc", namespaces=NAMESPACE)
            if priority == self.product_priority and link != self.base_url:
                links.append(link)
        return links
