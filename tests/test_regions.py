import unittest
from moroccokit import REGIONS, find_region


class RegionTests(unittest.TestCase):
    def test_twelve_regions_with_unique_codes(self):
        self.assertEqual(len(REGIONS), 12)
        self.assertEqual(sorted(r["code"] for r in REGIONS), list(range(1, 13)))

    def test_lookup_ignores_accents_case_and_dashes(self):
        for q in ["Fès-Meknès", "fes meknes", "FES-MEKNES", "فاس مكناس"]:
            self.assertEqual(find_region(q)["code"], 3, q)
        self.assertEqual(find_region("l'oriental")["code"], 2)

    def test_unknown(self):
        self.assertIsNone(find_region("Atlantis"))
        self.assertIsNone(find_region(""))
        self.assertIsNone(find_region(None))


if __name__ == "__main__":
    unittest.main()
