from .base import PrestaShopScraper


class DziarajScraper(PrestaShopScraper):
    shop_name = "Dziaraj"
    base_url = "https://dziaraj.pl/"

    def get_specifications(self, soup):
        specifications = {}
        for item in soup.select("ul#cechy li"):
            name_tag = item.select_one(".fname")
            value_tag = item.select_one(".fvalue")
            if name_tag and value_tag:
                name = name_tag.get_text(strip=True)
                specifications[name] = value_tag.get_text(" ", strip=True)
        return specifications