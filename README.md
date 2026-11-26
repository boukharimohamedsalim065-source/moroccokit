# moroccokit

Small helpers for Moroccan data, in plain Python with **no dependencies**.

If you build invoices, shops, forms or delivery apps for Morocco, you end up
rewriting the same things: checking a phone number, validating a RIB, writing
an amount in French words. This package does those jobs and is covered by tests.

## Install

```bash
pip install moroccokit
```

Python 3.9 or newer.

## What it does

### Phone numbers

```python
from moroccokit import normalize\_phone, phone\_type, format\_phone\_national

normalize\_phone("06 12 34 56 78")      # '+212612345678'
normalize\_phone("+212 (0)612345678")   # '+212612345678'
phone\_type("0522123456")               # 'landline'
format\_phone\_national("+212612345678") # '06 12 34 56 78'
```

### CIN (national ID number)

```python
from moroccokit import is\_valid\_cin, normalize\_cin

is\_valid\_cin("ab 123456")   # True
normalize\_cin("ab 123456")  # 'AB123456'
```

Format check only: the CIN has no public checksum, so this cannot confirm
that a card really exists.

### RIB and IBAN

```python
from moroccokit import rib\_is\_valid, rib\_to\_iban, iban\_is\_valid, format\_rib

rib\_is\_valid("011519000001205000534921")   # True (checks the 2-digit key)
rib\_to\_iban("011519000001205000534921")    # 'MA64011519000001205000534921'
iban\_is\_valid("MA64 0115 1900 0001 2050 0053 4921")  # True
format\_rib("011519000001205000534921")     # '011 519 0000012050005349 21'
```

A valid result means the number is well formed. It does not prove the account exists.

### Dirham amounts, in figures and in words

```python
from moroccokit import format\_mad, amount\_to\_words\_fr

format\_mad(1234.5)                       # '1 234,50 MAD'
format\_mad(1234.5, lang="en")            # 'MAD 1,234.50'
amount\_to\_words\_fr("1234.56")
# 'mille deux cent trente-quatre dirhams et cinquante-six centimes'
amount\_to\_words\_fr(2\_000\_000, capitalize=True)
# 'Deux millions de dirhams'
```

Handles the tricky French rules (`quatre-vingts` vs `quatre-vingt mille`,
`soixante et onze`, `deux cents` vs `deux cent mille`, `un million de`).
Amounts use `Decimal`, never float arithmetic.

### Regions

```python
from moroccokit import find\_region

find\_region("fes meknes")   # {'code': 3, 'fr': 'Fès-Meknès', 'ar': 'فاس مكناس'}
```

The 12 regions, in French and Arabic, matched without caring about accents or dashes.

## Run the tests

```bash
git clone https://github.com/boukharimohamedsalim065-source/moroccokit.git
cd moroccokit
PYTHONPATH=src python -m unittest discover -s tests -v
```

## Roadmap

* Provinces and prefectures
* Amount in words in Arabic
* Bank names for the RIB bank codes (needs a verified source first)
* ICE / IF / RC number validation

Ideas and pull requests are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT, see [LICENSE](LICENSE).

