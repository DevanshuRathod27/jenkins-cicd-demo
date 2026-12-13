import unittest
from app import get_message

class TestApp(unittest.TestCase):
    def test_message(self):
        self.assertIn("Jenkins", get_message())

if __name__ == "__main__":
    unittest.main()
