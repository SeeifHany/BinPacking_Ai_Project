
from collections import Counter
from math import isfinite
from typing import Sequence

Number = int | float


def _is_positive_number(value):
    """Check whether a value is a valid positive number."""
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and isfinite(value)
        and value > 0
    )


def validate_input(items: Sequence[Number], bin_capacity: Number) -> None:
    """
    Validate the Bin Packing problem input.

    Raises:
        TypeError: If items is not a list or tuple.
        ValueError: If any input value is invalid.
    """

    if not isinstance(items, (list, tuple)):
        raise TypeError("Items must be a list or tuple.")

    if not items:
        raise ValueError("At least one item is required.")

    if not _is_positive_number(bin_capacity):
        raise ValueError("Bin capacity must be a positive number.")

    for index, size in enumerate(items, start=1):

        if not _is_positive_number(size):
            raise ValueError(
                f"Item {index} must have a positive size."
            )

        if size > bin_capacity:
            raise ValueError(
                f"Item {index} exceeds the bin capacity."
            )


def validate_solution(items, bin_capacity, bins):
    """
    Check whether a solution satisfies all Bin Packing constraints.

    Returns:
        (True, message) if valid.
        (False, error_message) otherwise.
    """

    try:
        validate_input(items, bin_capacity)
    except (TypeError, ValueError) as error:
        return False, str(error)

    if not isinstance(bins, (list, tuple)):
        return False, "Bins must be a list or tuple."

    packed_items = []

    for bin_index, bin_items in enumerate(bins, start=1):

        if not isinstance(bin_items, (list, tuple)):
            return False, f"Bin {bin_index} has an invalid structure."

        if not bin_items:
            return False, f"Bin {bin_index} is empty."

        for item in bin_items:

            if not _is_positive_number(item):
                return False, f"Bin {bin_index} contains an invalid item."

        total_size = sum(bin_items)

        if (
            total_size > bin_capacity
            and abs(total_size - bin_capacity) > 1e-9
        ):
            return False, f"Bin {bin_index} exceeds its capacity."

        packed_items.extend(bin_items)

    # Make sure every original item appears exactly once.
    if Counter(packed_items) != Counter(items):
        return False, "Some items are missing, duplicated, or extra."

    return True, "Valid solution."
