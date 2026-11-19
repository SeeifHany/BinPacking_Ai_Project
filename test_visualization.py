
import unittest

from visualization import draw_bins, plot_convergence


class TestVisualization(unittest.TestCase):

    def test_draw_bins(self):
        bins = [[5, 3], [4, 2, 2], [4, 4]]

        fig = draw_bins(bins, 8)

        self.assertIsNotNone(fig)
        self.assertEqual(len(fig.axes), 1)

    def test_plot_convergence(self):
        history = [
            {"generation": 1, "best_fitness": 0.25},
            {"generation": 2, "best_fitness": 0.33},
            {"generation": 3, "best_fitness": 0.33},
            {"generation": 4, "best_fitness": 0.50},
        ]

        fig = plot_convergence(history)

        self.assertIsNotNone(fig)
        self.assertEqual(len(fig.axes), 1)


if __name__ == "__main__":
    unittest.main()
