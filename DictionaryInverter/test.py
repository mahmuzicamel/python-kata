import unittest

from DictionaryInverter.main import DictionaryInverter


class TestInvertDict(unittest.TestCase):

    def setUp(self):
        self.inverter = DictionaryInverter()

    def test_example(self):
        self.assertEqual(
            {"1": ["a", "c"], "2": ["b"]},
            self.inverter.invert_dict({"a": "1", "b": "2", "c": "1"}),
        )

    def test_single_value(self):
        self.assertEqual(
            self.inverter.invert_dict({"x": "42"}),
            {"42": ["x"]}
        )

    def test_multiple_same_value(self):
        self.assertEqual(
            self.inverter.invert_dict({"x": "y", "a": "y", "b": "y"}),
            {"y": ["x", "a", "b"]}
        )

    def test_empty(self):
        self.assertEqual(
            self.inverter.invert_dict({}),
            {}
        )

    def test_keys_and_values_overlap(self):
        self.assertEqual(
            self.inverter.invert_dict({"a": "b", "b": "a"}),
            {"b": ["a"], "a": ["b"]}
        )

if __name__ == "__main__":
    unittest.main()
