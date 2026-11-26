import unittest
from moroccokit import (
    rib_is_valid, rib_key, rib_to_iban, iban_to_rib, iban_is_valid,
    format_rib, format_iban, bank_code,
)

RIB = "011519000001205000534921"
IBAN = "MA64011519000001205000534921"


class BankTests(unittest.TestCase):
    def test_valid_rib_and_iban(self):
        self.assertTrue(rib_is_valid(RIB))
        self.assertTrue(rib_is_valid("011 519 0000012050005349 21"))
        self.assertTrue(iban_is_valid(IBAN))
        self.assertTrue(iban_is_valid("ma64 0115 1900 0001 2050 0053 4921"))

    def test_corrupted_values_are_rejected(self):
        self.assertFalse(rib_is_valid("011519000001205000534922"))  # wrong key
        self.assertFalse(rib_is_valid("0115190000012050005349"))    # too short
        self.assertFalse(rib_is_valid("01151900000120500053492a"))
        self.assertFalse(iban_is_valid("MA65011519000001205000534921"))
        self.assertFalse(iban_is_valid("FR64011519000001205000534921"))
        self.assertFalse(iban_is_valid(""))
        self.assertFalse(iban_is_valid(None))

    def test_key(self):
        self.assertEqual(rib_key(RIB[:22]), "21")
        with self.assertRaises(ValueError):
            rib_key("123")

    def test_conversions(self):
        self.assertEqual(rib_to_iban(RIB), IBAN)
        self.assertEqual(iban_to_rib(IBAN), RIB)
        self.assertIsNone(iban_to_rib("MA00"))
        with self.assertRaises(ValueError):
            rib_to_iban("011519000001205000534922")

    def test_rib_key_roundtrip_on_generated_ribs(self):
        for body in ["0" * 22, "9" * 22, "123456789012345678901 2".replace(" ", "")]:
            rib = body + rib_key(body)
            self.assertTrue(rib_is_valid(rib), rib)
            self.assertTrue(iban_is_valid(rib_to_iban(rib)), rib)

    def test_formatting_and_bank_code(self):
        self.assertEqual(format_rib(RIB), "011 519 0000012050005349 21")
        self.assertEqual(format_iban(IBAN), "MA64 0115 1900 0001 2050 0053 4921")
        self.assertEqual(bank_code(RIB), "011")
        self.assertEqual(bank_code(IBAN), "011")
        self.assertIsNone(bank_code("nope"))


if __name__ == "__main__":
    unittest.main()
