from .base import PrestaShopScraper


class BarberDtsScraper(PrestaShopScraper):
    shop_name = "Barber DTS"
    base_url = "https://www.barberdts.com/pl/"
    page_param = "p"
    links_selector = "a.product-item-link"
    categories = {
        "Farby": "tattoo-ink.html",
        "Maszynki": "tattoo-machines.html",
        "Igły i kartridże": "tattoo-needles.html",
        "Gryfy i dzioby": "grips-tips.html",
        "Zasilanie": "power-supplies.html",
        "Materiały eksploatacyjne": "studio-supplies.html",
        "Pielęgnacja": "tattoo-aftercare.html",
        "Meble": "tattoo-furniture.html",
        "Zestawy": "zestawy-do-tatuazu.html",
        "Piercing": "piercing.html",
    }

    def get_availability(self, soup):
        text = " ".join(soup.get_text(" ").split())
        return "Dostępność: W magazynie" in text