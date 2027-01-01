import unittest
from calculator import add, subtract

class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(2,3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(9,5), 4)

    def test_add_negative(self):
        self.assertEqual(add(-3, -4), -7)

if __name__ == "__main__":
    unittest.main()
