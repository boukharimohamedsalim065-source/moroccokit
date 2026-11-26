import unittest
from decimal import Decimal
from moroccokit import format_mad, amount_to_words_fr

NB = "\u00a0"


class FormatTests(unittest.TestCase):
    def test_fr(self):
        self.assertEqual(format_mad(1234.5), f"1{NB}234,50{NB}MAD")
        self.assertEqual(format_mad("1234567.891"), f"1{NB}234{NB}567,89{NB}MAD")
        self.assertEqual(format_mad(0), f"0,00{NB}MAD")
        self.assertEqual(format_mad(-15), f"-15,00{NB}MAD")
        self.assertEqual(format_mad(99, symbol="DH"), f"99,00{NB}DH")

    def test_en_and_rounding(self):
        self.assertEqual(format_mad(Decimal("1234.565"), lang="en"), "MAD 1,234.57")

    def test_errors(self):
        for bad in ["abc", float("nan"), None]:
            with self.assertRaises(ValueError):
                format_mad(bad)
        with self.assertRaises(ValueError):
            format_mad(1, lang="ar")


class WordsTests(unittest.TestCase):
    CASES = {
        "0": "zéro dirham",
        "1": "un dirham",
        "2": "deux dirhams",
        "16": "seize dirhams",
        "17": "dix-sept dirhams",
        "21": "vingt et un dirhams",
        "31": "trente et un dirhams",
        "61": "soixante et un dirhams",
        "70": "soixante-dix dirhams",
        "71": "soixante et onze dirhams",
        "77": "soixante-dix-sept dirhams",
        "80": "quatre-vingts dirhams",
        "81": "quatre-vingt-un dirhams",
        "90": "quatre-vingt-dix dirhams",
        "91": "quatre-vingt-onze dirhams",
        "99": "quatre-vingt-dix-neuf dirhams",
        "100": "cent dirhams",
        "101": "cent un dirhams",
        "200": "deux cents dirhams",
        "280": "deux cent quatre-vingts dirhams",
        "999": "neuf cent quatre-vingt-dix-neuf dirhams",
        "1000": "mille dirhams",
        "1001": "mille un dirhams",
        "2000": "deux mille dirhams",
        "80000": "quatre-vingt mille dirhams",
        "200000": "deux cent mille dirhams",
        "1234.56": "mille deux cent trente-quatre dirhams et cinquante-six centimes",
        "0.01": "un centime",
        "0.50": "cinquante centimes",
        "1.01": "un dirham et un centime",
        "1000000": "un million de dirhams",
        "2000000": "deux millions de dirhams",
        "1000001": "un million un dirhams",
        "1200000": "un million deux cent mille dirhams",
        "200000000": "deux cents millions de dirhams",
        "1000000000": "un milliard de dirhams",
    }

    def test_cases(self):
        for amount, expected in self.CASES.items():
            self.assertEqual(amount_to_words_fr(amount), expected, amount)

    def test_capitalize(self):
        self.assertEqual(amount_to_words_fr(5, capitalize=True), "Cinq dirhams")

    def test_errors(self):
        with self.assertRaises(ValueError):
            amount_to_words_fr(-1)
        with self.assertRaises(ValueError):
            amount_to_words_fr(10**12)
        with self.assertRaises(ValueError):
            amount_to_words_fr("x")


if __name__ == "__main__":
    unittest.main()
