
import random
from time import perf_counter
from math import ceil

from core.problem import validate_input



def decode_chromosome(chromosome, items, capacity):
    bins = []
    bin_loads = []

    for item_index in chromosome:
        if not isinstance(item_index, int) or not 0 <= item_index < len(items):
            raise ValueError(f"Invalid chromosome gene: {item_index}")

        item = items[item_index]
        placed = False

        for i in range(len(bins)):
            if bin_loads[i] + item <= capacity + 1e-9:
                bins[i].append(item)
                bin_loads[i] += item
                placed = True
                break

        if placed is False:
            bins.append([item])
            bin_loads.append(item)

    return bins



def fitness_function(chromosome, items, capacity):
    bins = decode_chromosome(chromosome, items, capacity)
    return 1.0 / len(bins)


def tournament_selection(population, fitness_scores, tournament_size, rng):

    candidates = rng.sample(
        range(len(population)),
        min(tournament_size, len(population))
    )

    winner = max(
        candidates,
        key=lambda i: fitness_scores[i]
    )

    return population[winner][:]


def order_crossover(parent1, parent2, rng):

    size = len(parent1)

    if size < 2:
        return parent1[:]

    start, end = sorted(rng.sample(range(size), 2))

    child = [None] * size

    child[start:end + 1] = parent1[start:end + 1]

    remaining = [
        gene for gene in parent2 if gene not in child
    ]

    positions = [
        i for i in range(size) if child[i] is None
    ]

    for position, gene in zip(positions, remaining):
        child[position] = gene

    return child


def swap_mutation(chromosome, rng):

    mutated = chromosome[:]

    if len(mutated) >= 2:
        i, j = rng.sample(range(len(mutated)), 2)

        mutated[i], mutated[j] = (
            mutated[j], mutated[i]
        )

    return mutated


def solve_genetic(
    items,
    capacity,
    population_size=100,
    generations=200,
    crossover_rate=0.8,
    mutation_rate=0.1,
    tournament_size=3,
    seed=None
):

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

    rng = random.Random(seed)

    start_time = perf_counter()

    number_of_items = len(items)

    # Step 1: Initialize Population
    population = []

    for _ in range(population_size):
        chromosome = list(range(number_of_items))
        rng.shuffle(chromosome)
        population.append(chromosome)

    # Step 2: Evaluate Population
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

    # Step 3: Evolution
    for generation in range(generations):

        new_population = []

        # Elitism
        new_population.append(best_chromosome[:])

        while len(new_population) < population_size:

            # Selection
            parent1 = tournament_selection(
                population, fitness_scores,
                tournament_size, rng
            )

            parent2 = tournament_selection(
                population, fitness_scores,
                tournament_size, rng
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

            new_population.append(child)

        # Step 4: Evaluate New Generation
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
        "history": history,
        "optimal": len(best_solution) == lower_bound
    }
