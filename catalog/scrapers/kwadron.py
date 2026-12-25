from decimal import Decimal
from functools import lru_cache
from urllib.parse import urldefrag

import requests
from bs4 import BeautifulSoup
from protego import Protego

BASE_URL = "https://www.kwadron.pl/"
USER_AGENT = "TattooHubBot/0.1 (student project)"
HEADERS = {"User-Agent": USER_AGENT}
TIMEOUT = 10


@lru_cache(maxsize=1)
def get_robots():
    """Download and parse robots.txt only once per run."""
    response = requests.get(
        f"{BASE_URL}robots.txt", headers=HEADERS, timeout=TIMEOUT
    )
    if response.status_code == 404:
        return Protego.parse("")
    response.raise_for_status()
    return Protego.parse(response.text)

def fetch_soup(url):
    if not url.startswith(BASE_URL):
        raise ValueError("This is not a Kwadron URL.")
    if not get_robots().can_fetch(url, USER_AGENT):
        raise ValueError("robots.txt does not allow this URL.")

    response = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")

def get_meta(soup, name):
    tag = soup.find("meta", property=name)
    return tag.get("content", "").strip() if tag else ""

def get_product_links(category_url):
    soup = fetch_soup(category_url)
    links = [
        urldefrag(tag["href"]).url
        for tag in soup.select(".product-miniature a[href*='.html']")
    ]
    # Removes duplicates and keeps the original order
    return list(dict.fromkeys(links))

def get_specifications(soup):
    """Return product parameters as a dictionary."""
    specifications = {}
    for name_tag in soup.select("section.product-features dt"):
        value_tag = name_tag.find_next_sibling("dd")
        if value_tag:
            name = name_tag.get_text(strip=True)
            specifications[name] = value_tag.get_text(" ", strip=True)
    return specifications

def scrape_product(url):
    soup = fetch_soup(url)
    name = get_meta(soup, "og:title")
    price = get_meta(soup, "product:price:amount")
    if not name or not price:
        raise ValueError("Product name or price not found.")

    return {
        "name": name,
        "brand": get_meta(soup, "product:brand"),
        "description": get_meta(soup, "og:description"),
        "price": Decimal(price).quantize(Decimal("0.01")),
        "is_available": get_meta(soup, "og:availability") == "instock",
        "specifications": get_specifications(soup),
    }