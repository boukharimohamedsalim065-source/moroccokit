"""Moroccan dirham (MAD): display formatting and amounts in French words.

amount_to_words_fr is what you need for invoices
("Arrêtée la présente facture à la somme de ...").
All maths uses Decimal, never float arithmetic.
"""

from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import Union

Number = Union[int, float, str, Decimal]

_NBSP = "\u00a0"


def _to_decimal(amount: Number) -> Decimal:
    try:
        value = amount if isinstance(amount, Decimal) else Decimal(str(amount))
    except (InvalidOperation, ValueError):
        raise ValueError(f"Invalid amount: {amount!r}")
    if not value.is_finite():
        raise ValueError(f"Invalid amount: {amount!r}")
    return value


def format_mad(amount: Number, *, symbol: str = "MAD", lang: str = "fr") -> str:
    """Format an amount.

    fr: '1 234,56 MAD'  (non-breaking spaces, comma decimal)
    en: 'MAD 1,234.56'
    """
    if lang not in ("fr", "en"):
        raise ValueError("lang must be 'fr' or 'en'")
    value = _to_decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    sign = "-" if value < 0 else ""
    whole, frac = f"{abs(value):.2f}".split(".")
    if lang == "fr":
        grouped = f"{int(whole):,}".replace(",", _NBSP)
        return f"{sign}{grouped},{frac}{_NBSP}{symbol}"
    return f"{sign}{symbol} {int(whole):,}.{frac}"


# --- French number to words -------------------------------------------

_UNITS = [
    "zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit",
    "neuf", "dix", "onze", "douze", "treize", "quatorze", "quinze", "seize",
]
_TENS = {2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante", 6: "soixante"}


def _under_100(n: int, final: bool) -> str:
    if n < 17:
        return _UNITS[n]
    if n < 20:
        return "dix-" + _UNITS[n - 10]
    tens, unit = divmod(n, 10)
    if tens in _TENS:
        base = _TENS[tens]
        if unit == 0:
            return base
        if unit == 1:
            return base + " et un"
        return f"{base}-{_UNITS[unit]}"
    if tens == 7:  # 70-79 = soixante + (10-19)
        if n == 71:
            return "soixante et onze"
        return "soixante-" + _under_100(n - 60, final)
    if tens == 8:
        if unit == 0:
            return "quatre-vingts" if final else "quatre-vingt"
        return f"quatre-vingt-{_UNITS[unit]}"
    # 90-99 = quatre-vingt + (10-19)
    return "quatre-vingt-" + _under_100(n - 80, final)


def _under_1000(n: int, final: bool) -> str:
    hundreds, rest = divmod(n, 100)
    parts = []
    if hundreds:
        if hundreds == 1:
            word = "cent"
        else:
            word = _UNITS[hundreds] + " cent"
        if hundreds > 1 and rest == 0 and final:
            word += "s"
        parts.append(word)
    if rest:
        parts.append(_under_100(rest, final))
    return " ".join(parts)


def _int_to_words(n: int) -> str:
    if n == 0:
        return "zéro"
    if n >= 10**12:
        raise ValueError("Amount too large (max 999 999 999 999)")
    milliards, rem = divmod(n, 10**9)
    millions, rem = divmod(rem, 10**6)
    thousands, units = divmod(rem, 1000)

    parts = []
    if milliards:
        w = _under_1000(milliards, True)
        parts.append(f"{w} milliard{'s' if milliards > 1 else ''}")
    if millions:
        w = _under_1000(millions, True)
        parts.append(f"{w} million{'s' if millions > 1 else ''}")
    if thousands:
        # 'mille' is invariable and nothing before it takes a plural s.
        parts.append("mille" if thousands == 1
                     else _under_1000(thousands, False) + " mille")
    if units:
        parts.append(_under_1000(units, True))
    return " ".join(parts)


def amount_to_words_fr(amount: Number, *, capitalize: bool = False) -> str:
    """Write a MAD amount in French words.

    >>> amount_to_words_fr("1234.56")
    'mille deux cent trente-quatre dirhams et cinquante-six centimes'
    """
    value = _to_decimal(amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if value < 0:
        raise ValueError("Negative amounts are not supported")
    dirhams = int(value)
    centimes = int((value - dirhams) * 100)

    parts = []
    if dirhams or not centimes:
        words = _int_to_words(dirhams)
        # Exact millions/milliards take "de": "un million de dirhams".
        if dirhams >= 10**6 and dirhams % 10**6 == 0:
            words += " de"
        parts.append(f"{words} dirham{'s' if dirhams > 1 else ''}")
    if centimes:
        parts.append(
            f"{_int_to_words(centimes)} centime{'s' if centimes > 1 else ''}"
        )
    text = " et ".join(parts)
    return text[:1].upper() + text[1:] if capitalize else text
