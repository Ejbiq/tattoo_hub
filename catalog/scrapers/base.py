import time
from decimal import Decimal
from functools import cached_property
from urllib.parse import urldefrag, urljoin

import requests
from bs4 import BeautifulSoup
from protego import Protego

USER_AGENT = "TattooHubBot/0.1 (student project)"
HEADERS = {"User-Agent": USER_AGENT}
TIMEOUT = 10


class BaseScraper:
    shop_name = ""
    base_url = ""
    categories = {}
    page_param = "page"
    specifications_selector = ""
    links_selector = ".product-miniature a[href*='.html']"

    @cached_property
    def robots(self):
        response = requests.get(
            urljoin(self.base_url, "/robots.txt"),
            headers=HEADERS,
            timeout=TIMEOUT,
        )
        if response.status_code == 404:
            return Protego.parse("")
        response.raise_for_status()
        return Protego.parse(response.text)

    def fetch_soup(self, url):
        if not url.startswith(self.base_url):
            raise ValueError(f"This is not a {self.shop_name} URL.")
        if not self.robots.can_fetch(url, USER_AGENT):
            raise ValueError("robots.txt does not allow this URL.")
        response = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
        response.raise_for_status()
        return BeautifulSoup(response.text, "html.parser")

    @staticmethod
    def get_meta(soup, name):
        tag = soup.find("meta", property=name)
        return tag.get("content", "").strip() if tag else ""

    def get_availability(self, soup):
        return self.get_meta(soup, "og:availability") == "instock"

    def get_price(self, soup):
        return self.get_meta(soup, "product:price:amount")

    def get_product_links(self, category_url):
        soup = self.fetch_soup(category_url)
        links = [
            urldefrag(urljoin(category_url, tag["href"])).url
            for tag in soup.select(self.links_selector)
        ]
        return list(dict.fromkeys(links))

    def get_all_product_links(self, category_url, max_pages=100):
        links = {}  # A dict keeps order and removes duplicates
        for page in range(1, max_pages + 1):
            time.sleep(2)
            found = self.get_product_links(f"{category_url}?{self.page_param}={page}")
            new_links = [link for link in found if link not in links]
            if not new_links:
                break
            links.update(dict.fromkeys(new_links))
        return list(links)

    def get_specifications(self, soup):
        if not self.specifications_selector:
            return {}
        specifications = {}
        for name_tag in soup.select(self.specifications_selector):
            value_tag = name_tag.find_next_sibling("dd")
            if value_tag:
                name = name_tag.get_text(strip=True)
                specifications[name] = value_tag.get_text(" ", strip=True)
        return specifications

    def scrape_product(self, url):
        soup = self.fetch_soup(url)
        name = self.get_meta(soup, "og:title")
        price = self.get_price(soup)
        if not name or not price:
            raise ValueError("Product name or price not found.")
        return {
            "name": name,
            "brand": self.get_meta(soup, "product:brand"),
            "description": self.get_meta(soup, "og:description"),
            "specifications": self.get_specifications(soup),
            "price": Decimal(price).quantize(Decimal("0.01")),
            "is_available": self.get_availability(soup),
            "image_url": self.get_meta(soup, "og:image"),
        }
