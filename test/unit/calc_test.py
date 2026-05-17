import unittest
from unittest.mock import patch
import pytest

from app.calc import Calculator, InvalidPermissions


def mocked_validation(*args, **kwargs):
    return True

def mocked_validation_fail(*args, **kwargs):
    return False

@pytest.mark.unit
class TestCalculate(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_add_method_returns_correct_result(self):
        self.assertEqual(4, self.calc.add(2, 2))
        self.assertEqual(0, self.calc.add(2, -2))
        self.assertEqual(0, self.calc.add(-2, 2))
        self.assertEqual(1, self.calc.add(1, 0))
        self.assertEqual(3.16, self.calc.add(2.1, 1.06))
        self.assertEqual(-0.5, self.calc.add(12.0, -12.500))
        self.assertEqual(0.0, self.calc.add(-2.0, 2.0))
        self.assertEqual(1.9999999999999999, self.calc.add(2.0, 0.0000000000000001))
        self.assertEqual(9.0, self.calc.add(6, 3.0))
        self.assertEqual(0.125, self.calc.add(5.125, -5))
        self.assertEqual(-1.24, self.calc.add(-2, 0.76))
        self.assertEqual(1.0, self.calc.add(1.0, 0))

    def test_substract_method_returns_correct_result(self):
        self.assertEqual(0, self.calc.substract(2, 2))
        self.assertEqual(4, self.calc.substract(2, -2))
        self.assertEqual(-4, self.calc.substract(-2, 2))
        self.assertEqual(1, self.calc.substract(1, 0))

        self.assertEqual(22.86, self.calc.substract(31.1, 8.24))
        self.assertEqual(4.0, self.calc.substract(2.7, -1.3))
        self.assertEqual(-4.32, self.calc.substract(-2.16, 2.16))
        self.assertEqual(1.0, self.calc.substract(1.0, 0.0))

        self.assertEqual(11.335, self.calc.substract(16.335, 5))
        self.assertEqual(8.3, self.calc.substract(7, -1.3))
        self.assertEqual(-213.84, self.calc.substract(2.16, 216))
        self.assertEqual(-10.0, self.calc.substract(-1, 9.0))

    def test_divide_method_returns_correct_result(self):
        self.assertEqual(1, self.calc.divide(2, 2))
        self.assertEqual(1.5, self.calc.divide(3, 2))
        self.assertEqual(-1.5, self.calc.divide(-3, 2))
        self.assertEqual(-1.5, self.calc.divide(3, -2))
        self.assertEqual(1.5, self.calc.divide(-3, -2))
        self.assertEqual(6, self.calc.divide(-3, -0.5))
        self.assertEqual(-0.6, self.calc.divide(0.3, -0.5))

    def test_add_method_fails_with_nan_parameter(self):
        self.assertRaises(TypeError, self.calc.add, "2", 2)
        self.assertRaises(TypeError, self.calc.add, 2, "2")
        self.assertRaises(TypeError, self.calc.add, "2", "2")
        self.assertRaises(TypeError, self.calc.add, None, 2)
        self.assertRaises(TypeError, self.calc.add, 2, None)
        self.assertRaises(TypeError, self.calc.add, object(), 2)
        self.assertRaises(TypeError, self.calc.add, 2, object())
        self.assertRaises(TypeError, self.calc.add, [9], 2)
        self.assertRaises(TypeError, self.calc.add, 2, [9])
        self.assertRaises(TypeError, self.calc.add, float('nan'), 245)
        self.assertRaises(TypeError, self.calc.add, -45.01, float('nan'))
        self.assertRaises(TypeError, self.calc.add, float('inf'), -25.99)
        self.assertRaises(TypeError, self.calc.add, 0.746, float('inf'))
        self.assertRaises(TypeError, self.calc.add, float('-inf'), 457)
        self.assertRaises(TypeError, self.calc.add, 77, float('-inf'))
    
    def test_substract_method_fails_with_nan_parameter(self):
        self.assertRaises(TypeError, self.calc.substract, "2", 2)
        self.assertRaises(TypeError, self.calc.substract, 7.8, "2")
        self.assertRaises(TypeError, self.calc.substract, "21", "2,5")
        self.assertRaises(TypeError, self.calc.substract, None, 11)
        self.assertRaises(TypeError, self.calc.substract, 66.0, None)
        self.assertRaises(TypeError, self.calc.substract, object(), 2)
        self.assertRaises(TypeError, self.calc.substract, 2, object())
        self.assertRaises(TypeError, self.calc.substract, [5.001], 2)
        self.assertRaises(TypeError, self.calc.substract, 2, [6.66])
        self.assertRaises(TypeError, self.calc.substract, float('nan'), 2.715)
        self.assertRaises(TypeError, self.calc.substract, 2.945, float('nan'))
        self.assertRaises(TypeError, self.calc.substract, float('inf'), -72.5)
        self.assertRaises(TypeError, self.calc.substract, -746, float('inf'))
        self.assertRaises(TypeError, self.calc.substract, float('-inf'), 0.457)
        self.assertRaises(TypeError, self.calc.substract, 9.99, float('-inf'))

    def test_divide_method_fails_with_nan_parameter(self):
        self.assertRaises(TypeError, self.calc.divide, "2", 2)
        self.assertRaises(TypeError, self.calc.divide, 2, "2")
        self.assertRaises(TypeError, self.calc.divide, "2", "2")

    def test_divide_method_fails_with_division_by_zero(self):
        self.assertRaises(TypeError, self.calc.divide, 2, 0)
        self.assertRaises(TypeError, self.calc.divide, 2, -0)
        self.assertRaises(TypeError, self.calc.divide, 0, 0)
        self.assertRaises(TypeError, self.calc.divide, "0", 0)

    def test_square_root_method_returns_correct_result(self):
        self.assertEqual(2, self.calc.square_root(4))
        self.assertEqual(0, self.calc.square_root(0))
        self.assertEqual(3, self.calc.square_root(9))
        self.assertEqual(1.4142135623730951, self.calc.square_root(2))
        self.assertEqual(0.5, self.calc.square_root(0.25))
    
    def test_square_root_method_fails_with_negative_number(self):
        self.assertRaises(TypeError, self.calc.square_root, -1)
        self.assertRaises(TypeError, self.calc.square_root, -0.1)
    
    def test_square_root_method_fails_with_nan_parameter(self):
        self.assertRaises(TypeError, self.calc.square_root, "9")        
        self.assertRaises(TypeError, self.calc.square_root, "x")
        self.assertRaises(TypeError, self.calc.square_root, None)
        self.assertRaises(TypeError, self.calc.square_root, object())
        self.assertRaises(TypeError, self.calc.square_root, [81])
        self.assertRaises(TypeError, self.calc.square_root, float('nan'))
        self.assertRaises(TypeError, self.calc.square_root, float('inf'))
        self.assertRaises(TypeError, self.calc.square_root, float('-inf'))

    def test_power_method_returns_correct_result(self):
        self.assertEqual(4, self.calc.power(2.0, 2))
        self.assertEqual(1, self.calc.power(2, 0))
        self.assertEqual(0.25, self.calc.power(2, -2))
        self.assertEqual(8, self.calc.power(2, 3))
        self.assertEqual(0.125, self.calc.power(2, -3.0))
    
    def test_power_method_fails_with_nan_parameter(self):
        self.assertRaises(TypeError, self.calc.power, "2", 2)
        self.assertRaises(TypeError, self.calc.power, 2, "2")
        self.assertRaises(TypeError, self.calc.power, "2", "2")
        self.assertRaises(TypeError, self.calc.power, None, 2)
        self.assertRaises(TypeError, self.calc.power, 2, None)
        self.assertRaises(TypeError, self.calc.power, object(), 2)
        self.assertRaises(TypeError, self.calc.power, 2, object())
        self.assertRaises(TypeError, self.calc.power, [1], 2)
        self.assertRaises(TypeError, self.calc.power, 2, [1])
        self.assertRaises(TypeError, self.calc.power, float('nan'), 9)
        self.assertRaises(TypeError, self.calc.power, float('inf'), 3)
        self.assertRaises(TypeError, self.calc.power, float('-inf'), -5)
        self.assertRaises(TypeError, self.calc.power, 25,float('nan'))
        self.assertRaises(TypeError, self.calc.power, 0.25, float('inf'))
        self.assertRaises(TypeError, self.calc.power, -1 , float('-inf'))
    
    def test_log10_method_returns_correct_result(self):
        self.assertEqual(2, self.calc.log10(100.0))
        self.assertEqual(0, self.calc.log10(1))
        self.assertEqual(1, self.calc.log10(10.0))
        self.assertEqual(3, self.calc.log10(1000))
        self.assertEqual(0.3010299956639812, self.calc.log10(2))
    
    def test_log10_method_fails_with_non_positive_number(self):
        self.assertRaises(TypeError, self.calc.log10, -1)
        self.assertRaises(TypeError, self.calc.log10, 0)
        self.assertRaises(TypeError, self.calc.log10, "100")        
        self.assertRaises(TypeError, self.calc.log10, None)
        self.assertRaises(TypeError, self.calc.log10, object())
        self.assertRaises(TypeError, self.calc.log10, [100])
        self.assertRaises(TypeError, self.calc.log10, float('nan'))
        self.assertRaises(TypeError, self.calc.log10, float('inf'))
        self.assertRaises(TypeError, self.calc.log10, float('-inf'))

    @patch('app.util.validate_permissions', side_effect=mocked_validation, create=True)
    def test_multiply_method_returns_correct_result(self, _validate_permissions):
        self.assertEqual(4, self.calc.multiply(2, 2))
        self.assertEqual(0, self.calc.multiply(1, 0))
        self.assertEqual(0, self.calc.multiply(-1, 0))
        self.assertEqual(-2, self.calc.multiply(-1, 2))
        self.assertEqual(4.5, self.calc.multiply(2.25, 2))
        self.assertEqual(-6.0, self.calc.multiply(1.20, -5.0))

    @patch('app.util.validate_permissions', side_effect=mocked_validation, create=True)
    def test_multiply_method_fails_with_non_positive_number(self, _validate_permissions):
        self.assertRaises(TypeError, self.calc.multiply, "2", 2.0)
        self.assertRaises(TypeError, self.calc.multiply, 2, "2")
        self.assertRaises(TypeError, self.calc.multiply, "2", "2")
        self.assertRaises(TypeError, self.calc.multiply, None, 2)
        self.assertRaises(TypeError, self.calc.multiply, 2, None)        
        self.assertRaises(TypeError, self.calc.multiply, True, 2.6)
        self.assertRaises(TypeError, self.calc.multiply, 9.5, False)
        self.assertRaises(TypeError, self.calc.multiply, object(), 2)
        self.assertRaises(TypeError, self.calc.multiply, 2.2, object())
        self.assertRaises(TypeError, self.calc.multiply, [1], 2.7)
        self.assertRaises(TypeError, self.calc.multiply, 2, [1.9])
        self.assertRaises(TypeError, self.calc.multiply, float('nan'), 10.0)
        self.assertRaises(TypeError, self.calc.multiply, float('inf'), 11.0)
        self.assertRaises(TypeError, self.calc.multiply, float('-inf'), 12.0)
        self.assertRaises(TypeError, self.calc.multiply, 7, float('nan'))
        self.assertRaises(TypeError, self.calc.multiply, -6, float('inf'))
        self.assertRaises(TypeError, self.calc.multiply, 55,float('-inf'))

    @patch('app.util.validate_permissions', side_effect=mocked_validation_fail, create=True)
    def test_multiply_method_fails_with_invalid_permissions(self, _validate_permissions):
        with self.assertRaises(InvalidPermissions):
            self.calc.multiply(2, 2)
        with self.assertRaises(InvalidPermissions):
            self.calc.multiply(1, 0)
        with self.assertRaises(InvalidPermissions):
            self.calc.multiply(-1, 0)
        with self.assertRaises(InvalidPermissions):
            self.calc.multiply(-1, 2)



if __name__ == "__main__":  # pragma: no cover
    unittest.main()
