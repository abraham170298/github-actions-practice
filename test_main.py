import unittest

from main import add, multiply


class TestMathOperations(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(add(10, 5), 15)

    def test_multiplication(self):
        self.assertEqual(multiply(10, 5), 50)


if __name__ == "__main__":
    unittest.main()
