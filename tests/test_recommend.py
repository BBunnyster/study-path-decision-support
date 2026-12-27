import math
import unittest
from recommend import rank


class RecommendationTests(unittest.TestCase):
    def setUp(self):
        self.items = [{"name": "Б", "scores": [5, 0, 0, 0]}, {"name": "А", "scores": [0, 5, 0, 0]}]

    def test_first_weight(self):
        self.assertEqual(rank(self.items, [1, 0, 0, 0]), [("Б", 5.0), ("А", 0.0)])

    def test_tie_is_alphabetic(self):
        self.assertEqual([x[0] for x in rank(self.items, [1, 1, 0, 0])], ["А", "Б"])

    def test_reject_zero_weights(self):
        with self.assertRaises(ValueError): rank(self.items, [0, 0, 0, 0])

    def test_reject_negative_or_wrong_count(self):
        for weights in ([1, -1, 0, 0], [1, 2, 3], [True, 0, 0, 0]):
            with self.subTest(weights=weights), self.assertRaises(ValueError): rank(self.items, weights)

    def test_reject_invalid_scores(self):
        for value in (-1, 6, math.nan, math.inf, True, "5"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                rank([{"name": "А", "scores": [value, 0, 0, 0]}], [1, 0, 0, 0])

    def test_empty_catalog(self):
        with self.assertRaises(ValueError): rank([], [1, 0, 0, 0])


if __name__ == "__main__": unittest.main()
