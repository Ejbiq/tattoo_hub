from .barberdts import BarberDtsScraper
from .celtic import CelticSupplyScraper
from .dziaraj import DziarajScraper
from .kwadron import KwadronScraper

SCRAPERS = {
    "kwadron": KwadronScraper,
    "dziaraj": DziarajScraper,
    "barberdts": BarberDtsScraper,
    "celtic": CelticSupplyScraper,
}
