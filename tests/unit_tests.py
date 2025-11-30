import unittest
from src.classes import A

class UnitTests(unittest.TestCase):
    def test_true(self):
        a = A()
        self.assertTrue(a.return_true())

if __name__ == '__main__':
    unittest.main()