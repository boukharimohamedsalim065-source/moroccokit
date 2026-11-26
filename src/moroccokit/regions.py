"""The 12 regions of Morocco (2015 administrative division)."""

import unicodedata
from typing import Optional

REGIONS = [
    {"code": 1, "fr": "Tanger-Tétouan-Al Hoceïma", "ar": "طنجة تطوان الحسيمة"},
    {"code": 2, "fr": "L'Oriental", "ar": "الجهة الشرقية"},
    {"code": 3, "fr": "Fès-Meknès", "ar": "فاس مكناس"},
    {"code": 4, "fr": "Rabat-Salé-Kénitra", "ar": "الرباط سلا القنيطرة"},
    {"code": 5, "fr": "Béni Mellal-Khénifra", "ar": "بني ملال خنيفرة"},
    {"code": 6, "fr": "Casablanca-Settat", "ar": "الدار البيضاء سطات"},
    {"code": 7, "fr": "Marrakech-Safi", "ar": "مراكش آسفي"},
    {"code": 8, "fr": "Drâa-Tafilalet", "ar": "درعة تافيلالت"},
    {"code": 9, "fr": "Souss-Massa", "ar": "سوس ماسة"},
    {"code": 10, "fr": "Guelmim-Oued Noun", "ar": "كلميم واد نون"},
    {"code": 11, "fr": "Laâyoune-Sakia El Hamra", "ar": "العيون الساقية الحمراء"},
    {"code": 12, "fr": "Dakhla-Oued Ed-Dahab", "ar": "الداخلة وادي الذهب"},
]


def _fold(text: str) -> str:
    """Lowercase, remove accents and punctuation so 'fes meknes' matches."""
    nfkd = unicodedata.normalize("NFKD", text)
    stripped = "".join(c for c in nfkd if not unicodedata.combining(c))
    return "".join(c for c in stripped.lower() if c.isalnum())


def find_region(name: str) -> Optional[dict]:
    """Find a region by French or Arabic name, ignoring accents/case/dashes."""
    if not isinstance(name, str) or not name.strip():
        return None
    key = _fold(name)
    for region in REGIONS:
        if key in (_fold(region["fr"]), _fold(region["ar"])):
            return region
    return None
