import unittest

from LetterCounter.main import LetterCounter


class MyTestCase(unittest.TestCase):
    def test_letter_counter(self):
        letter_counter = LetterCounter()
        self.assertEqual(letter_counter.letter_count("Amel mag Maggi!"),
                         {'a': 3, 'm': 3, 'e': 1, 'l': 1, 'g': 3, 'i': 1})  # add assertion here

    def test_letter_counter_most_common(self):
        letter_counter = LetterCounter()
        self.assertEqual(letter_counter.most_common("Die drei häufigsten Buchstaben hier sind sicher e, n und r!"), [('e', 7), ('i', 6), ('n', 5)])
if __name__ == '__main__':
    unittest.main()
