from .kwadron import KwadronScraper
from .dziaraj import DziarajScraper
from .barberdts import BarberDtsScraper
from .celtic import CelticSupplyScraper
from .orakon import OrakonScraper

SCRAPERS = {"kwadron": KwadronScraper,
            "dziaraj": DziarajScraper,
            "barberdts": BarberDtsScraper,
            "celtic": CelticSupplyScraper,
            "orakon": OrakonScraper,
            
}