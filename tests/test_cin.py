import unittest
from moroccokit import is_valid_cin, normalize_cin


class CinTests(unittest.TestCase):
    def test_valid(self):
        for v in ["AB123456", "A12345", "ab123456", "AB 123456", "a-12345", "K123456"]:
            self.assertTrue(is_valid_cin(v), v)

    def test_normalize(self):
        self.assertEqual(normalize_cin(" ab 123456 "), "AB123456")

    def test_invalid(self):
        for v in ["", "123456", "ABC12345", "AB1234", "AB1234567", "A1B2345", None, 12345]:
            self.assertFalse(is_valid_cin(v), repr(v))


if __name__ == "__main__":
    unittest.main()
