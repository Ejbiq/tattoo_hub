from .base import BaseScraper
from .sitemap import SitemapMixin


class BarberDtsScraper(SitemapMixin, BaseScraper):
    shop_name = "Barber DTS"
    base_url = "https://www.barberdts.com/pl/"
    links_selector = "a.product-item-link"
    product_priority = "1.0"

    def get_availability(self, soup):
        text = " ".join(soup.get_text(" ").split())
        return "Dostępność: W magazynie" in text
