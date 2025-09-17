import unittest

from MergeIntervals.main import MergeIntervals


class MergeIntervalsTest(unittest.TestCase):
    def setUp(self):
        self.merger = MergeIntervals()

    def test_overlapping(self):
        # Standardfall mit Überlappung
        self.assertEqual(
            self.merger.merge_intervals([(1, 3), (2, 6), (8, 10), (9, 18)]),
            [(1, 6), (8, 18)]
        )

    def test_full_chain(self):
        # Überlappen in Kette
        self.assertEqual(
            self.merger.merge_intervals([(1, 2), (2, 3), (3, 4)]),
            [(1, 4)]
        )

    def test_inner_interval(self):
        # Ein Intervall liegt komplett im anderen
        self.assertEqual(
            self.merger.merge_intervals([(1, 10), (2, 3), (4, 5)]),
            [(1, 10)]
        )

    def test_unordered(self):
        # Ungeordnete Eingabe
        self.assertEqual(
            self.merger.merge_intervals([(5, 8), (1, 3), (2, 6)]),
            [(1, 8)]
        )

    def test_touching(self):
        # Berührende Intervalle
        self.assertEqual(
            self.merger.merge_intervals([(1, 2), (2, 3), (3, 5)]),
            [(1, 5)]
        )

    def test_non_overlapping(self):
        # Kein Überlappen
        self.assertEqual(
            self.merger.merge_intervals([(1, 2), (4, 6), (8, 10)]),
            [(1, 2), (4, 6), (8, 10)]
        )

    def test_empty(self):
        # Leere Liste
        self.assertEqual(
            self.merger.merge_intervals([]),
            []
        )

    def test_single_interval(self):
        # Nur ein Intervall
        self.assertEqual(
            self.merger.merge_intervals([(3, 7)]),
            [(3, 7)]
        )

    def test_same_interval(self):
        # Doppelte Intervalle
        self.assertEqual(
            self.merger.merge_intervals([(1, 5), (1, 5), (1, 5)]),
            [(1, 5)]
        )

    def test_big_chain(self):
        # Viele zusammenhängende Intervalle
        self.assertEqual(
            self.merger.merge_intervals([(1, 2), (2, 4), (4, 8), (8, 16), (15, 20)]),
            [(1, 20)]
        )

if __name__ == '__main__':
    unittest.main()
