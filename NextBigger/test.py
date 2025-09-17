import unittest

from NextBigger.main import NextBigger


class TestNextBigger(unittest.TestCase):

    def setUp(self):
        self.nextBigger = NextBigger()

    def test_basic(self):
        self.assertEqual(self.nextBigger.next_bigger(12), 21)
        self.assertEqual(self.nextBigger.next_bigger(513), 531)
        self.assertEqual(self.nextBigger.next_bigger(2017), 2071)
        self.assertEqual(self.nextBigger.next_bigger(123), 132)

    def test_just_bigger(self):
        # self.assertEqual(self.nextBigger.next_bigger(12345), 12354)
        # self.assertEqual(self.nextBigger.next_bigger(12453), 12534)
        self.assertEqual(self.nextBigger.next_bigger(59884848459853), 59884848483559)

    def test_descending(self):
        self.assertEqual(self.nextBigger.next_bigger(21), -1)
        self.assertEqual(self.nextBigger.next_bigger(54321), -1)
        self.assertEqual(self.nextBigger.next_bigger(987654321), -1)

    def test_same_digits(self):
        self.assertEqual(self.nextBigger.next_bigger(11), -1)
        self.assertEqual(self.nextBigger.next_bigger(333), -1)
        self.assertEqual(self.nextBigger.next_bigger(4444444), -1)

    def test_big_number(self):
        self.assertEqual(self.nextBigger.next_bigger(123456789), 123456798)
        self.assertEqual(self.nextBigger.next_bigger(9876543210), -1)

    def test_single_digit(self):
        self.assertEqual(self.nextBigger.next_bigger(5), -1)
        self.assertEqual(self.nextBigger.next_bigger(0), -1)

    def test_two_digits(self):
        self.assertEqual(self.nextBigger.next_bigger(19), 91)
        self.assertEqual(self.nextBigger.next_bigger(98), -1)

if __name__ == "__main__":
    unittest.main()
