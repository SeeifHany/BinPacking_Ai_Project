
import random
from time import perf_counter
from math import ceil

from core.problem import validate_input

from algorithms.genetic import (
    decode_chromosome,
    fitness_function,
    tournament_selection,
    order_crossover,
    swap_mutation
)


def local_search(
    chromosome,
    items,
    capacity,
    iterations,
    rng
):
    """
    Improve a chromosome using Swap-based Hill Climbing.
    """

    current = chromosome[:]

    current_fitness = fitness_function(
        current, items, capacity
    )

    for _ in range(iterations):

        candidate = swap_mutation(current, rng)

        candidate_fitness = fitness_function(
            candidate, items, capacity
        )

        # Accept only an improvement.
        if candidate_fitness > current_fitness:

            current = candidate
            current_fitness = candidate_fitness

    return current

def solve_memetic(
    items,
    capacity,
    population_size=100,
    generations=200,
    crossover_rate=0.8,
    mutation_rate=0.1,
    tournament_size=3,
    local_search_iterations=20,
    seed=None
):
    """
    Solve Bin Packing using a Memetic Algorithm.
    Combines Genetic Algorithm with Local Search.
    """

    validate_input(items, capacity)

    if population_size < 2:
        raise ValueError("Population size must be at least 2.")

    if generations < 1:
        raise ValueError("Generations must be at least 1.")

    if not 0 <= crossover_rate <= 1:
        raise ValueError("Invalid crossover rate.")

    if not 0 <= mutation_rate <= 1:
        raise ValueError("Invalid mutation rate.")

    if tournament_size < 1:
        raise ValueError("Tournament size must be positive.")

    if local_search_iterations < 0:
        raise ValueError("Local search iterations cannot be negative.")

    rng = random.Random(seed)

    start_time = perf_counter()

    number_of_items = len(items)

    # Step 1: Initialize Population
    population = []

    for _ in range(population_size):
        chromosome = list(range(number_of_items))
        rng.shuffle(chromosome)
        population.append(chromosome)

    fitness_scores = [
        fitness_function(ch, items, capacity)
        for ch in population
    ]

    best_index = max(
        range(population_size),
        key=lambda i: fitness_scores[i]
    )

    best_chromosome = population[best_index][:]
    best_fitness = fitness_scores[best_index]

    best_solution = decode_chromosome(
        best_chromosome, items, capacity
    )

    history = []

    # Step 2: Evolution
    for generation in range(generations):

        new_population = []

        # Elitism
        new_population.append(best_chromosome[:])

        while len(new_population) < population_size:

            # Selection
            parent1 = tournament_selection(
                population,
                fitness_scores,
                tournament_size,
                rng
            )

            parent2 = tournament_selection(
                population,
                fitness_scores,
                tournament_size,
                rng
            )

            # Crossover
            if rng.random() < crossover_rate:
                child = order_crossover(
                    parent1, parent2, rng
                )
            else:
                child = parent1[:]

            # Mutation
            if rng.random() < mutation_rate:
                child = swap_mutation(child, rng)

            # Local Search
            child = local_search(
                child,
                items,
                capacity,
                local_search_iterations,
                rng
            )

            new_population.append(child)

        # Step 3: Evaluate New Generation
        population = new_population

        fitness_scores = [
            fitness_function(ch, items, capacity)
            for ch in population
        ]

        
        generation_best_index = max(
            range(population_size),
            key=lambda i: fitness_scores[i]
        )

        generation_best_fitness = fitness_scores[
            generation_best_index
        ]

        average_fitness = sum(fitness_scores) / len(fitness_scores)

        if generation_best_fitness > best_fitness:

            best_fitness = generation_best_fitness

            best_chromosome = population[
                generation_best_index
            ][:]

            best_solution = decode_chromosome(
                best_chromosome, items, capacity
            )

        history.append({
            "generation": generation + 1,
            "best_fitness": best_fitness,
            "generation_best_fitness": generation_best_fitness,
            "average_fitness": average_fitness,
            "number_of_bins": len(best_solution)
        })


    execution_time = perf_counter() - start_time

    lower_bound = ceil(
        sum(items) / capacity - 1e-12
    )

    return {
        "solution": best_solution,
        "number_of_bins": len(best_solution),
        "fitness": best_fitness,
        "execution_time": execution_time,
        "generations": generations,
        "local_search_iterations": local_search_iterations,
        "history": history,
        "optimal": len(best_solution) == lower_bound
    }
