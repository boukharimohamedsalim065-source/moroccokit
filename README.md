# moroccokit

Small helpers for Moroccan data, in plain Python with **no dependencies**.

If you build invoices, shops, forms or delivery apps for Morocco, you end up
rewriting the same things: checking a phone number, validating a RIB, writing
an amount in French words. This package does those jobs and is covered by tests.

## Install

```bash
pip install git+https://github.com/boukharimohamedsalim065-source/moroccokit.git
```

Python 3.9 or newer.

## What it does

### Phone numbers
```python
from moroccokit import normalize_phone, phone_type, format_phone_national

normalize_phone("06 12 34 56 78")      # '+212612345678'
normalize_phone("+212 (0)612345678")   # '+212612345678'
phone_type("0522123456")               # 'landline'
format_phone_national("+212612345678") # '06 12 34 56 78'
```

### CIN (national ID number)
```python
from moroccokit import is_valid_cin, normalize_cin

is_valid_cin("ab 123456")   # True
normalize_cin("ab 123456")  # 'AB123456'
```
Format check only: the CIN has no public checksum, so this cannot confirm
that a card really exists.

### RIB and IBAN
```python
from moroccokit import rib_is_valid, rib_to_iban, iban_is_valid, format_rib

rib_is_valid("011519000001205000534921")   # True (checks the 2-digit key)
rib_to_iban("011519000001205000534921")    # 'MA64011519000001205000534921'
iban_is_valid("MA64 0115 1900 0001 2050 0053 4921")  # True
format_rib("011519000001205000534921")     # '011 519 0000012050005349 21'
```
A valid result means the number is well formed. It does not prove the account exists.

### Dirham amounts, in figures and in words
```python
from moroccokit import format_mad, amount_to_words_fr

format_mad(1234.5)                       # '1 234,50 MAD'
format_mad(1234.5, lang="en")            # 'MAD 1,234.50'
amount_to_words_fr("1234.56")
# 'mille deux cent trente-quatre dirhams et cinquante-six centimes'
amount_to_words_fr(2_000_000, capitalize=True)
# 'Deux millions de dirhams'
```
Handles the tricky French rules (`quatre-vingts` vs `quatre-vingt mille`,
`soixante et onze`, `deux cents` vs `deux cent mille`, `un million de`).
Amounts use `Decimal`, never float arithmetic.

### Regions
```python
from moroccokit import find_region

find_region("fes meknes")   # {'code': 3, 'fr': 'Fès-Meknès', 'ar': 'فاس مكناس'}
```
The 12 regions, in French and Arabic, matched without caring about accents or dashes.

## Run the tests

```bash
git clone https://github.com/boukharimohamedsalim065-source/moroccokit.git
cd moroccokit
PYTHONPATH=src python -m unittest discover -s tests -v
```

## Roadmap

- Provinces and prefectures
- Amount in words in Arabic
- Bank names for the RIB bank codes (needs a verified source first)
- ICE / IF / RC number validation

Ideas and pull requests are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT, see [LICENSE](LICENSE).
