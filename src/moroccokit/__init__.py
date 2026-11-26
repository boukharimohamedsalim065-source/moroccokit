"""moroccokit: small helpers for Moroccan data. No dependencies."""

from .phone import (
    is_valid_phone,
    normalize_phone,
    phone_type,
    format_phone_national,
    format_phone_international,
)
from .cin import is_valid_cin, normalize_cin
from .bank import (
    rib_is_valid,
    rib_key,
    rib_to_iban,
    iban_to_rib,
    iban_is_valid,
    format_rib,
    format_iban,
    bank_code,
)
from .currency import format_mad, amount_to_words_fr
from .regions import REGIONS, find_region

__version__ = "0.1.0"

__all__ = [
    "is_valid_phone", "normalize_phone", "phone_type",
    "format_phone_national", "format_phone_international",
    "is_valid_cin", "normalize_cin",
    "rib_is_valid", "rib_key", "rib_to_iban", "iban_to_rib",
    "iban_is_valid", "format_rib", "format_iban", "bank_code",
    "format_mad", "amount_to_words_fr",
    "REGIONS", "find_region",
]
