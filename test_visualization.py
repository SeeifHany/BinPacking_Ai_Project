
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
            {
                "generation": 1,
                "best_fitness": 0.25,
                "generation_best_fitness": 0.25,
                "average_fitness": 0.20
            },
            {
                "generation": 2,
                "best_fitness": 0.33,
                "generation_best_fitness": 0.33,
                "average_fitness": 0.28
            },
            {
                "generation": 3,
                "best_fitness": 0.33,
                "generation_best_fitness": 0.33,
                "average_fitness": 0.30
            },
            {
                "generation": 4,
                "best_fitness": 0.50,
                "generation_best_fitness": 0.50,
                "average_fitness": 0.40
            },
        ]

        fig = plot_convergence(history)

        self.assertIsNotNone(fig)
        self.assertEqual(len(fig.axes), 1)
        self.assertEqual(len(fig.axes[0].lines), 3)

    def test_plot_convergence_empty_history(self):
        fig = plot_convergence([])

        self.assertIsNotNone(fig)


if __name__ == "__main__":
    unittest.main()
