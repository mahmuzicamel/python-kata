import unittest

from FizzBuzz.main import FizzBuzzer


class FizzBuzzTestcase(unittest.TestCase):

    def test_emptyArray(self):
        fizz_buzzer = FizzBuzzer()
        self.assertEqual(fizz_buzzer.fizz_buzz(0), [])  # add assertion here

    def test_until_one(self):
        fizz_buzzer = FizzBuzzer()
        self.assertEqual(fizz_buzzer.fizz_buzz(1), ['1'])

    def test_until_five(self):
        fizz_buzzer = FizzBuzzer()
        self.assertEqual(fizz_buzzer.fizz_buzz(5), ['1', '2', 'Fizz', '4', 'Buzz'])

if __name__ == '__main__':
    unittest.main()
