
import csv
from statistics import mean

from algorithms.backtracking import solve_backtracking
from algorithms.genetic import solve_genetic
from algorithms.memetic import solve_memetic


DATASETS = [
    {
        "name": "Small",
        "items": [4, 3, 5, 4, 1, 2, 4],
        "capacity": 8
    },
    {
        "name": "Medium",
        "items": [7, 5, 6, 4, 3, 8, 2, 5, 6, 4, 3, 7],
        "capacity": 10
    },
    {
        "name": "Large",
        "items": [
            8, 7, 6, 5, 4, 3, 2, 9, 8, 7,
            6, 5, 4, 3, 2, 9, 8, 7, 6, 5,
            4, 3, 2, 9, 8, 7, 6, 5, 4, 3
        ],
        "capacity": 15
    },
    {
        "name": "Challenging",
        "items": [6, 6, 6, 5, 5, 5, 2, 2, 2, 2, 2, 2],
        "capacity": 10
    },
    {
        "name": "Search Challenge",
        "items": [3, 3, 2, 2, 2, 2],
        "capacity": 7
    }
]


def run_experiments(repetitions=5):

    if repetitions < 1:
        raise ValueError("Repetitions must be at least 1.")

    rows = []

    for dataset in DATASETS:

        items = dataset["items"]
        capacity = dataset["capacity"]

        algorithms = {
            "Backtracking": lambda: solve_backtracking(
                items, capacity
            ),

            "Genetic": lambda: solve_genetic(
                items,
                capacity,
                population_size=100,
                generations=200,
                crossover_rate=0.8,
                mutation_rate=0.1
            ),

            "Memetic": lambda: solve_memetic(
                items,
                capacity,
                population_size=100,
                generations=200,
                crossover_rate=0.8,
                mutation_rate=0.1,
                local_search_iterations=20
            )
        }

        for algorithm_name, run in algorithms.items():

            results = []

            for _ in range(repetitions):
                results.append(run())

            rows.append({
                "Dataset": dataset["name"],
                "Algorithm": algorithm_name,
                "Items Count": len(items),
                "Average Bins": mean(
                    r["number_of_bins"] for r in results
                ),
                "Average Execution Time": mean(
                    r["execution_time"] for r in results
                ),
                "Best Bins": min(
                    r["number_of_bins"] for r in results
                ),
                "Optimality Proven": all(
                    r.get("optimal", False) for r in results
                )
            })

    fieldnames = [
        "Dataset",
        "Algorithm",
        "Items Count",
        "Average Bins",
        "Average Execution Time",
        "Best Bins",
        "Optimality Proven"
    ]

    with open("experiment_results.csv", "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(rows)

    print("Experiments completed successfully.")
    print("Results saved to experiment_results.csv")


if __name__ == "__main__":
    run_experiments()
