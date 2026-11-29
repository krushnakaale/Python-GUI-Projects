import unittest
from converter_logic import convert
class TestConverter(unittest.TestCase):
    def test_length(self): self.assertEqual(convert(1,'Length','Meter','Centimeter'),100)
    def test_weight(self): self.assertAlmostEqual(convert(1,'Weight','Pound','Kilogram'),.45359237)
    def test_temperature(self): self.assertAlmostEqual(convert(32,'Temperature','Fahrenheit','Celsius'),0)
    def test_kelvin(self): self.assertAlmostEqual(convert(0,'Temperature','Celsius','Kelvin'),273.15)
    def test_invalid(self):
        for x in ('nan','inf','abc'):
            with self.assertRaises(ValueError): convert(x,'Length','Meter','Foot')
    def test_absolute_zero(self):
        with self.assertRaises(ValueError): convert(-1,'Temperature','Kelvin','Celsius')
    def test_storage(self): self.assertEqual(convert(1,'Digital Storage','KiB','Byte'),1024)
    def test_speed(self): self.assertAlmostEqual(convert(36,'Speed','km/h','m/s'),10)
    def test_area(self): self.assertEqual(convert(1,'Area','Hectare','Square meter'),10000)
    def test_volume(self): self.assertEqual(convert(1,'Volume','Liter','Milliliter'),1000)
    def test_time(self): self.assertEqual(convert(1,'Time','Hour','Second'),3600)
