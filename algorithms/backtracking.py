
from math import ceil
from time import perf_counter

from core.problem import validate_input


def first_fit_decreasing(items, capacity):
    """
    Generate an initial solution using First Fit Decreasing.
    This solution gives Backtracking an initial upper bound.
    """

    bins = []
    loads = []

    for item in sorted(items, reverse=True):
        placed = False

        for i in range(len(bins)):
            if loads[i] + item <= capacity + 1e-9:
                bins[i].append(item)
                loads[i] += item
                placed = True
                break

        if not placed:
            bins.append([item])
            loads.append(item)

    return bins


def solve_backtracking(items, capacity):
    """
    Solve the Bin Packing Problem using exact Backtracking
    with Branch and Bound pruning.
    """

    validate_input(items, capacity)

    start_time = perf_counter()

    # Larger items are placed first to improve pruning.
    sorted_items = sorted(items, reverse=True)

    # Get an initial valid solution.
    best_bins = first_fit_decreasing(sorted_items, capacity)
    best_count = len(best_bins)

    nodes_explored = 0
    pruned_nodes = 0

    # The volume lower bound.
    lower_bound = ceil(sum(items) / capacity - 1e-12)

    # If the initial solution reaches the lower bound,
    # it is already guaranteed to be optimal.
    if best_count > lower_bound:

        bins = []
        bin_loads = []

        def backtrack(index):
            nonlocal best_bins, best_count
            nonlocal nodes_explored, pruned_nodes

            nodes_explored += 1

            # All items have been assigned.
            if index == len(sorted_items):

                if len(bins) < best_count:
                    best_count = len(bins)
                    best_bins = [b[:] for b in bins]

                return

            item = sorted_items[index]

            # Calculate remaining total volume.
            remaining_volume = sum(sorted_items[index:])

            # Calculate free space in existing bins.
            free_space = sum(
                capacity - load for load in bin_loads
            )

            # Lower bound on the number of additional bins.
            required_space = max(0, remaining_volume - free_space)

            additional_bins = ceil(
                required_space / capacity - 1e-12
            )

            # Branch and Bound pruning.
            if len(bins) + additional_bins >= best_count:
                pruned_nodes += 1
                return

            # Avoid exploring equivalent bins.
            seen_remaining = set()

            # Try placing the item in existing bins.
            for i in range(len(bins)):

                remaining_capacity = capacity - bin_loads[i]

                if remaining_capacity + 1e-9 < item:
                    continue

                if remaining_capacity in seen_remaining:
                    continue

                seen_remaining.add(remaining_capacity)

                bins[i].append(item)
                bin_loads[i] += item

                backtrack(index + 1)

                # Backtrack: undo the previous placement.
                bins[i].pop()
                bin_loads[i] -= item

            # Try opening a new bin only if it can improve
            # the current best solution.
            if len(bins) + 1 < best_count:

                bins.append([item])
                bin_loads.append(item)

                backtrack(index + 1)

                bins.pop()
                bin_loads.pop()

        backtrack(0)

    execution_time = perf_counter() - start_time

    return {
        "solution": best_bins,
        "number_of_bins": best_count,
        "execution_time": execution_time,
        "nodes_explored": nodes_explored,
        "pruned_nodes": pruned_nodes,
        "optimal": True
    }
# alo