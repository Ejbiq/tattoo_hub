import time
from functools import cached_property
from urllib.parse import urljoin

from .base import BaseScraper


class OrakonScraper(BaseScraper):
    shop_name = "Orakon"
    base_url = "https://orakon.pl/"
    links_selector = "a.product_name"

    @cached_property
    def categories(self):
        """Read all categories from the shop menu."""
        soup = self.fetch_soup(self.base_url)
        categories = {}
        for tag in soup.select('a[href*="/category/"]'):
            name = tag.get_text(strip=True)
            url = urljoin(self.base_url, tag["href"])
            if name:
                categories[name] = url.removeprefix(self.base_url)
        return categories

    def get_all_product_links(self, category_url, max_pages=100):
        links = {}
        url = category_url
        for _ in range(max_pages):
            time.sleep(2)
            soup = self.fetch_soup(url)
            for tag in soup.select(self.links_selector):
                links[urljoin(url, tag["href"])] = None

            next_tag = soup.find(
                "a", string=lambda text: text and text.strip() == "»"
            )
            if not next_tag or next_tag["href"] == "#":
                break
            url = urljoin(url, next_tag["href"])
        return list(links)

    def get_price(self, soup):
        tag = soup.select_one("#st_product_options-price-brutto")
        if not tag:
            return ""
        # "1 159,20 zł" -> "1159.20"
        digits = [char for char in tag.get_text() if char.isdigit() or char == ","]
        return "".join(digits).replace(",", ".")

    def get_availability(self, soup):
        tag = soup.select_one("#st_availability_info-value")
        return bool(tag) and tag.get_text(strip=True) == "Jest"

    def get_specifications(self, soup):
        specifications = {}
        for row in soup.select("table.table-sm tr"):
            cells = row.find_all("td")
            if len(cells) == 2:
                name = cells[0].get_text(strip=True)
                specifications[name] = cells[1].get_text(" ", strip=True)
        return specifications

    def scrape_product(self, url):
        data = super().scrape_product(url)
        data["brand"] = data["specifications"].get("Producent / Marka", "")
        return data