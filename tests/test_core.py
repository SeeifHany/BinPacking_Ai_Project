
import unittest
import math

from algorithms.backtracking import solve_backtracking
from algorithms.genetic import solve_genetic
from algorithms.memetic import solve_memetic

from core.problem import validate_input, validate_solution
from core.evaluation import calculate_fitness

def brute_force_min_bins(items, capacity):
    items = sorted(items, reverse=True)
    best = len(items)

    def search(index, bins):
        nonlocal best

        if len(bins) >= best:
            return

        if index == len(items):
            best = min(best, len(bins))
            return

        item = items[index]

        for i in range(len(bins)):
            if bins[i] + item <= capacity:
                bins[i] += item
                search(index + 1, bins)
                bins[i] -= item

        bins.append(item)
        search(index + 1, bins)
        bins.pop()

    search(0, [])
    return best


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
        
    def test_backtracking_finds_better_than_ffd(self):
        items = [3, 3, 2, 2, 2, 2]
        capacity = 7

        result = solve_backtracking(items, capacity)

        self.assertEqual(result["number_of_bins"], 2)
        self.assertTrue(result["optimal"])

        valid, message = validate_solution(
            items, capacity, result["solution"]
        )

        self.assertTrue(valid, message)  
        
    def test_backtracking_against_brute_force(self):
        test_cases = [
            ([3, 3, 2, 2, 2, 2], 7),
            ([4, 4, 4, 4], 8),
            ([6, 5, 4, 3, 2], 10),
            ([7, 6, 5, 4, 3, 2], 12),
            ([5, 5, 5, 5, 5, 5], 10),
        ]

        for items, capacity in test_cases:
            with self.subTest(items=items, capacity=capacity):
                expected = brute_force_min_bins(items, capacity)

                result = solve_backtracking(items, capacity)

                self.assertEqual(
                    result["number_of_bins"],
                    expected
                )

                self.assertTrue(result["optimal"])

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
