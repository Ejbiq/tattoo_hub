from .base import PrestaShopScraper


class DziarajScraper(PrestaShopScraper):
    shop_name = "Dziaraj"
    base_url = "https://dziaraj.pl/"

    categories = {
        "Maszynki": "12-maszynki-do-tatuazu",
        "Zasilanie": "13-zasilanie-sprzet-tattoo",
        "Igły": "14-igly-do-tatuazu",
        "Gryfy i dzioby": "15-gryfy-i-dzioby-do-tatuowania",
        "Farby": "16-certyfikowane-farby-tusze-do-tatuazu",
        "Higiena": "17-higiena-podczas-tatuowania",
        "Pielęgnacja": "18-kosmetyki-do-pielegnacji-tatuazu",
        "Przenoszenie wzoru": "19-przenoszenie-wzoru-tattoo",
        "Nauka": "20-nauka-tatuowania",
        "Studio": "57-wyposazenie-studia-tattoo",
        "Zestawy": "170-zestawy-do-tatuazu",
    }

    def get_specifications(self, soup):
        specifications = {}
        for item in soup.select("ul#cechy li"):
            name_tag = item.select_one(".fname")
            value_tag = item.select_one(".fvalue")
            if name_tag and value_tag:
                name = name_tag.get_text(strip=True)
                specifications[name] = value_tag.get_text(" ", strip=True)
        return specifications