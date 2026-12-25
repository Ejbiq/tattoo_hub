from .base import PrestaShopScraper


class KwadronScraper(PrestaShopScraper):
    shop_name = "Kwadron"
    base_url = "https://www.kwadron.pl/"
    specifications_selector = "section.product-features dt"