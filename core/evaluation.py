
from core.problem import validate_solution


def calculate_fitness(items, bin_capacity, bins):
    """
    Calculate solution fitness.

    Higher fitness means fewer bins.
    Invalid solutions receive zero fitness.
    """

    is_valid, message = validate_solution(
        items,
        bin_capacity,
        bins
    )

    if not is_valid:
        return 0.0

    number_of_bins = len(bins)

    if number_of_bins == 0:
        return 0.0

    return 1.0 / number_of_bins
