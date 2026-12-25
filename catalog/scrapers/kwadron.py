from .base import PrestaShopScraper


class KwadronScraper(PrestaShopScraper):
    shop_name = "Kwadron"
    base_url = "https://www.kwadron.pl/"
    specifications_selector = "section.product-features dt"

    categories = {
        "Cartridge i igły": "517-cartridge-i-igly",
        "Maszynki": "327-maszynki",
        "Farby": "309-farby-do-tatuazu",
        "Higiena": "933-higiena-i-dezynfekcja",
        "Kosmetyki": "283-kosmetyki-do-tatuazu",
        "Supply": "274-tattoo-supply",
        "PMU": "307-permanent-makeup",
    }