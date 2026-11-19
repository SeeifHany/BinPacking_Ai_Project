
import unittest
import math

from algorithms.backtracking import solve_backtracking
from algorithms.genetic import solve_genetic
from algorithms.memetic import solve_memetic

from core.problem import validate_input, validate_solution
from core.evaluation import calculate_fitness


class TestBinPackingCore(unittest.TestCase):

    def setUp(self):
        self.items = [4, 3, 5, 4, 1, 2, 4]
        self.capacity = 8

    # Input Validation

    def test_valid_input(self):
        validate_input(self.items, self.capacity)

    def test_item_exceeds_capacity(self):
        with self.assertRaises(ValueError):
            validate_input([4, 9], 8)

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            validate_input([4, 0, 2], 8)

    # Solution Validation

    def test_valid_solution(self):
        bins = [[4, 3], [5, 2, 1], [4, 4]]

        valid, message = validate_solution(
            self.items, self.capacity, bins
        )

        self.assertTrue(valid, message)

    def test_capacity_violation(self):
        bins = [[4, 3, 2], [5, 1], [4, 4]]

        valid, _ = validate_solution(
            self.items, self.capacity, bins
        )

        self.assertFalse(valid)

    def test_missing_item(self):
        bins = [[4, 3], [5, 2, 1]]

        valid, _ = validate_solution(
            self.items, self.capacity, bins
        )

        self.assertFalse(valid)

    def test_duplicate_item(self):
        bins = [[4, 3], [5, 2, 1], [4, 4, 4]]

        valid, _ = validate_solution(
            self.items, self.capacity, bins
        )

        self.assertFalse(valid)

    # Fitness

    def test_fitness_calculation(self):
        bins = [[4, 3], [5, 2, 1], [4, 4]]

        fitness = calculate_fitness(
            self.items, self.capacity, bins
        )

        self.assertAlmostEqual(fitness, 1 / 3)

    # Backtracking

    def test_backtracking_solution(self):
        result = solve_backtracking(self.items, self.capacity)

        self.assertEqual(result["number_of_bins"], 3)
        self.assertTrue(result["optimal"])

        valid, message = validate_solution(
            self.items, self.capacity, result["solution"]
        )

        self.assertTrue(valid, message)

    # Genetic Algorithm

    def test_genetic_solution(self):
        result = solve_genetic(
            self.items,
            self.capacity,
            population_size=30,
            generations=50,
            seed=42
        )

        valid, message = validate_solution(
            self.items, self.capacity, result["solution"]
        )

        self.assertTrue(valid, message)

        self.assertGreaterEqual(
            result["number_of_bins"], 3
        )

    def test_genetic_reproducibility(self):
        result1 = solve_genetic(
            self.items, self.capacity,
            population_size=30,
            generations=50,
            seed=42
        )

        result2 = solve_genetic(
            self.items, self.capacity,
            population_size=30,
            generations=50,
            seed=42
        )

        self.assertEqual(
            result1["solution"],
            result2["solution"]
        )

    def test_genetic_single_item(self):
        result = solve_genetic(
            [5], 8,
            population_size=10,
            generations=5,
            seed=42
        )

        self.assertEqual(result["number_of_bins"], 1)

    # Memetic Algorithm

    def test_memetic_solution(self):
        result = solve_memetic(
            self.items,
            self.capacity,
            population_size=20,
            generations=20,
            local_search_iterations=10,
            seed=42
        )

        valid, message = validate_solution(
            self.items, self.capacity, result["solution"]
        )

        self.assertTrue(valid, message)

        self.assertGreaterEqual(
            result["number_of_bins"], 3
        )

    def test_memetic_single_item(self):
        result = solve_memetic(
            [5], 8,
            population_size=10,
            generations=5,
            seed=42
        )

        self.assertEqual(result["number_of_bins"], 1)

    def test_memetic_reproducibility(self):
        result1 = solve_memetic(
            self.items, self.capacity,
            population_size=20,
            generations=20,
            seed=42
        )

        result2 = solve_memetic(
            self.items, self.capacity,
            population_size=20,
            generations=20,
            seed=42
        )

        self.assertEqual(
            result1["solution"],
            result2["solution"]
        )


if __name__ == "__main__":
    unittest.main()
