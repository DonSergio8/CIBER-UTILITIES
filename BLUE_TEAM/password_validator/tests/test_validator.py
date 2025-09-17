import unittest
from app.validator import is_valid_password

class TestPasswordValidator(unittest.TestCase):
    def test_valid_password(self):
        valid, errors = is_valid_password("Abcde123!")
        self.assertTrue(valid)
        self.assertEqual(errors, [])

    def test_invalid_password(self):
        valid, errors = is_valid_password("abc")
        self.assertFalse(valid)
        self.assertIn("Debe tener al menos 8 caracteres.", errors)
        self.assertIn("Debe contener al menos una letra mayúscula.", errors)
        self.assertIn("Debe contener al menos un número.", errors)
        self.assertIn("Debe contener al menos un símbolo especial.", errors)

if __name__ == "__main__":
    unittest.main()
