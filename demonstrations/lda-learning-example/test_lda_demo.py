import unittest

import numpy as np

from lda_demo import analyse, make_data, pooled_covariance


class TestLDA(unittest.TestCase):
    def test_pooled_covariance(self):
        x = np.array([[0., 0.], [2., 2.], [10., 10.], [12., 12.]])
        y = np.array([0, 0, 1, 1])
        np.testing.assert_allclose(pooled_covariance(x, y), [[2, 2], [2, 2]])

    def test_direction_matches_sklearn(self):
        x, y = make_data([[3, 5], [4.5, 5.5]], [[1, .75], [.75, 1]], 42)
        result = analyse(x, y)
        np.testing.assert_allclose(result["direction"], result["model_direction"], atol=1e-9)
        self.assertEqual(result["test_n"], 96)
        self.assertTrue(0 <= result["accuracy"] <= 1)

    def test_reproducible_data(self):
        args = ([[0, 0], [1, 1]], [[1, 0], [0, 1]], 12)
        x1, y1 = make_data(*args)
        x2, y2 = make_data(*args)
        np.testing.assert_array_equal(x1, x2)
        np.testing.assert_array_equal(y1, y2)


if __name__ == "__main__":
    unittest.main()
