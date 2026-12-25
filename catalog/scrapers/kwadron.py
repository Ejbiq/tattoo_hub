from decimal import Decimal

import requests
from bs4 import BeautifulSoup
from protego import Protego

BASE_URL = "https://www.kwadron.pl/"
USER_AGENT = "TattooHubBot/0.1 (student project)"
HEADERS = {"User-Agent": USER_AGENT}
TIMEOUT = 10

def is_allowed(url):
    """Checks whether robots.txt allows fetching the URL."""
    response = requests.get(
        f"{BASE_URL}robots.txt", headers=HEADERS, timeout=TIMEOUT
    )
    if response.status_code == 404:
        return True
    response.raise_for_status()
    return Protego.parse(response.text).can_fetch(url, USER_AGENT)

def get_meta(soup, name):
    tag = soup.find("meta", property=name)
    return tag.get("content", "").strip() if tag else ""

def scrape_product(url):
    if not url.startswith(BASE_URL):
        raise ValueError("This is not a Kwadron website URL.")
    if not is_allowed(url):
        raise ValueError("robots.txt does not allow this URL.")

    response = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    name = get_meta(soup, "og:title")
    price = get_meta(soup, "product:price:amount")
    if not name or not price:
        raise ValueError("Product name or price hasn't been found.")

    return {
        "name": name,
        "brand": get_meta(soup, "product:brand"),
        "description": get_meta(soup, "og:description"),
        "price": Decimal(price).quantize(Decimal("0.01")),
        "is_available": get_meta(soup, "og:availability") == "instock",
    }