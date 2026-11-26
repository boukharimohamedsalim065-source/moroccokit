import unittest
from moroccokit import (
    is_valid_phone, normalize_phone, phone_type,
    format_phone_national, format_phone_international,
)


class PhoneTests(unittest.TestCase):
    def test_all_common_written_forms_normalize_the_same(self):
        forms = [
            "0612345678", "06 12 34 56 78", "06-12-34-56-78", "06.12.34.56.78",
            "+212612345678", "+212 6 12 34 56 78", "00212612345678",
            "212612345678", "+212 (0)612345678", "  0612345678  ",
        ]
        for f in forms:
            self.assertEqual(normalize_phone(f), "+212612345678", f)

    def test_invalid_numbers(self):
        bad = ["", "0612", "061234567", "06123456789", "0112345678",
               "+33612345678", "abc", "0612 345 67a", None, 612345678, "+212"]
        for b in bad:
            self.assertIsNone(normalize_phone(b), repr(b))
            self.assertFalse(is_valid_phone(b))

    def test_types(self):
        self.assertEqual(phone_type("0612345678"), "mobile")
        self.assertEqual(phone_type("0712345678"), "mobile")
        self.assertEqual(phone_type("0522123456"), "landline")
        self.assertIsNone(phone_type("12345"))

    def test_formatting(self):
        self.assertEqual(format_phone_national("+212612345678"), "06 12 34 56 78")
        self.assertEqual(format_phone_international("0612345678"), "+212 6 12 34 56 78")
        with self.assertRaises(ValueError):
            format_phone_national("123")


if __name__ == "__main__":
    unittest.main()
