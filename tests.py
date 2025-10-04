
import unittest
from sort_packages import sort

class TestSortPackages(unittest.TestCase):
    def test_standard_small_light(self):
        self.assertEqual(sort(10, 10, 10, 5), "STANDARD")

    def test_bulky_by_volume_boundary(self):
        # 100 * 100 * 100 = 1,000,000 cm^3 -> bulky
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")

    def test_bulky_by_dimension_boundary(self):
        # One dimension exactly 150 -> bulky
        self.assertEqual(sort(150, 10, 10, 10), "SPECIAL")

    def test_heavy_boundary(self):
        # mass exactly 20 -> heavy
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")

    def test_rejected_both_bulky_and_heavy(self):
        self.assertEqual(sort(200, 10, 10, 25), "REJECTED")

    def test_zero_values(self):
        # zero dimensions => volume 0; mass 0 => standard
        self.assertEqual(sort(0, 0, 0, 0), "STANDARD")

    def test_negative_dimension_raises(self):
        with self.assertRaises(ValueError):
            sort(-1, 10, 10, 5)

    def test_negative_mass_raises(self):
        with self.assertRaises(ValueError):
            sort(10, 10, 10, -1)

    def test_non_numeric_raises(self):
        with self.assertRaises(TypeError):
            sort("10", 10, 10, 5)  # type: ignore

        with self.assertRaises(TypeError):
            sort(10, True, 10, 5)  # bool not allowed

if __name__ == "__main__":
    unittest.main()
