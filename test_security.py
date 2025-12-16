
import unittest
from security import validar_password

class TestSecurity(unittest.TestCase):
    def test_password_curt(self):
        self.assertFalse(validar_password('abc123'))
    
    def test_password_llarg(self):
        self.assertTrue(validar_password('abcdefghijk'))

if __name__ == '__main__':
    unittest.main()
