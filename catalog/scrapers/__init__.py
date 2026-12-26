from .kwadron import KwadronScraper
from .dziaraj import DziarajScraper
from .barberdts import BarberDtsScraper

SCRAPERS = {"kwadron": KwadronScraper,
            "dziaraj": DziarajScraper,
            "barberdts": BarberDtsScraper,
}