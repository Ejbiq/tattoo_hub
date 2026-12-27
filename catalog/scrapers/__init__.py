from .kwadron import KwadronScraper
from .dziaraj import DziarajScraper
from .barberdts import BarberDtsScraper
from .celtic import CelticSupplyScraper

SCRAPERS = {"kwadron": KwadronScraper,
            "dziaraj": DziarajScraper,
            "barberdts": BarberDtsScraper,
            "celtic": CelticSupplyScraper,            
}