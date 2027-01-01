import re
import unicodedata


def build_match_key(name):
    """Turn a product name into a comparable key."""
    text = name.lower().replace("ł", "l")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"(\d),(\d)", r"\1.\2", text)
    text = re.sub(r"(\d)\s*(ml|g|mm|szt)\b", r"\1\2", text)
    tokens = re.findall(r"\d+\.\d+[a-z]*|[a-z0-9]+", text)
    return " ".join(sorted(tokens))
