import unittest

from Palindromer.main import Palindromer


class MyTestCase(unittest.TestCase):
    def test_is_palindrome_one_word(self):
        palindromer = Palindromer()
        self.assertEqual(palindromer.is_palindrome('Lagerregal'), True)  # add assertion here

    def test_is_palindrome_a_sentance(self):
        palindromer = Palindromer()
        self.assertEqual(palindromer.is_palindrome('Eine güldne, gute Tugend: Lüge nie!'), True)

    def test_should_fail_if_not_a_palindrom(self):
        palindromer = Palindromer()
        self.assertEqual(palindromer.is_palindrome('Amel'), False)

    def test_if_palindrom_if_containing_alphanumeric(self):
        palindromer = Palindromer()
        self.assertEqual(palindromer.is_palindrome('Aha1aha'), True)
if __name__ == '__main__':
    unittest.main()
