import unittest
from cezar import cezar

class IntegerArithmeticTestCase(unittest.TestCase):
    def testAdd(self):
        self.assertEqual("".join(cezar("abc", 1)), "bcd")

if __name__ == "__main__":
    unittest.main()
