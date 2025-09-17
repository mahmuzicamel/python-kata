import unittest
from array import array

from UpperCaser.main import ArrayUtils


class MyTestCase(unittest.TestCase):
    def test_upper_works(self):
        array_utils = ArrayUtils()
        self.assertEqual(array_utils.upper(['a', 'b']), ['A', 'B'])  # add assertion here

    def test_reverser_works(self):
        array_utils = ArrayUtils()
        self.assertEqual(array_utils.reverse(['a', 'b']), ['b', 'a'])

    def test_reverse_yield(self):
        array_utils = ArrayUtils()
        result = list(array_utils.reverse_generator(['a', 'b']))
        self.assertEqual(result, ['b', 'a'])
if __name__ == '__main__':
    unittest.main()
