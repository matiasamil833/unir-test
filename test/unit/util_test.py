import unittest
import pytest

from app import util


@pytest.mark.unit
class TestUtil(unittest.TestCase):
    def test_convert_to_number_correct_param(self):
        self.assertEqual(4, util.convert_to_number("4"))
        self.assertEqual(0, util.convert_to_number("0"))
        self.assertEqual(0, util.convert_to_number("-0"))
        self.assertEqual(-1, util.convert_to_number("-1"))
        self.assertAlmostEqual(4.0, util.convert_to_number("4.0"), delta=0.0000001)
        self.assertAlmostEqual(0.0, util.convert_to_number("0.0"), delta=0.0000001)
        self.assertAlmostEqual(0.0, util.convert_to_number("-0.0"), delta=0.0000001)
        self.assertAlmostEqual(-1.0, util.convert_to_number("-1.0"), delta=0.0000001)

    def test_convert_to_number_invalid_type(self):
        self.assertRaises(TypeError, util.convert_to_number, "")
        self.assertRaises(TypeError, util.convert_to_number, 754)
        self.assertRaises(TypeError, util.convert_to_number, 3.145)
        self.assertRaises(TypeError, util.convert_to_number, "3.h")
        self.assertRaises(TypeError, util.convert_to_number, "3.68.8")
        self.assertRaises(TypeError, util.convert_to_number, "2,71")
        self.assertRaises(TypeError, util.convert_to_number, "s")
        self.assertRaises(TypeError, util.convert_to_number, None)
        self.assertRaises(TypeError, util.convert_to_number, object())
        self.assertRaises(TypeError, util.convert_to_number, [7,9])
        self.assertRaises(TypeError, util.convert_to_number, [9, ".", 457])
        self.assertRaises(TypeError, util.convert_to_number, True)


    def test_validate_permissions_correct_param(self):
        self.assertTrue(util.validate_permissions("multiply", "user1"))
        self.assertFalse(util.validate_permissions("multiply", "user2"))
        self.assertFalse(util.validate_permissions("multiply", 45))
        self.assertFalse(util.validate_permissions("multiply", None))
        self.assertFalse(util.validate_permissions("multiply", object()))
        self.assertFalse(util.validate_permissions("multiply", ["user1"]))
        self.assertFalse(util.validate_permissions("multiply", True))
