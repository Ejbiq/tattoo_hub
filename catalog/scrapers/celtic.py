from .base import BaseScraper
from .sitemap import SitemapMixin


class CelticSupplyScraper(SitemapMixin, BaseScraper):
    product_priority = "0.9"
    shop_name = "Celtic Supply"
    base_url = "https://www.celtic-supply.pl/"
    links_selector = ".product a.name"

    def scrape_product(self, url):
        data = super().scrape_product(url)
        data["name"] = data["name"].removesuffix(" | Celtic Supply")
        return data

    def get_availability(self, soup):
        label = soup.select_one(".availability-label")
        return bool(label) and label.get_text(strip=True) == "Na stanie"

    def get_specifications(self, soup):
        specifications = {}
        for row in soup.select("table.detail-parameters tr"):
            name_tag = row.find("th")
            value_tag = row.find("td")
            if name_tag and value_tag:
                name = name_tag.get_text(strip=True).rstrip(":")
                specifications[name] = value_tag.get_text(" ", strip=True)
        return specifications
