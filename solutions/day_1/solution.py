import enum
import functools
import math
import os


CURRENT_DIR = os.path.realpath(os.path.dirname(__file__))


class Commonality(enum.Enum):
    MOST_COMMON = enum.auto()
    LEAST_COMMON = enum.auto()


def get_product_of_ids(puzzle_ids: list[str], commonality: Commonality) -> int:
    """
    Get the product of the numerical ids based on their commonality.

    We allow commonality to be most or least common. In practise this
    just means ordering the list of sorted IDs in different directions.

    :param puzzle_ids: list of puzzle ids containing duplicates
    :param commonality: commonality to order by
    :return: product of first or last 3 ids based on commonality
    """
    id_to_count = {
        unique_id: puzzle_ids.count(unique_id)
        for unique_id in set(puzzle_ids)
    }

    sorted_ids = sorted(
        list(id_to_count.items()),
        key=lambda item: item[1], 
        reverse=(commonality == Commonality.MOST_COMMON)
    )
    
    return math.prod([int(id_) for id_, _ in sorted_ids[:3]])


def main() -> None:
    """
    Main entrypoint for day 1 of the advent of code solution.
    """
    # Load the puzzle input from the file system and convert it
    # to a list of items - one item per line.
    puzzle_input = os.path.join(CURRENT_DIR, "puzzle_input.txt")
    with open(puzzle_input, "rt") as f:
        puzzle_ids = f.read().splitlines()

    # Both parts of the puzzle use the same data-set so we can create
    # a partial with the puzzle ids already passed as the first arg.
    get_result = functools.partial(get_product_of_ids, puzzle_ids)

    # Results for part one and part 2 of the puzzle.
    print(f"Part one: {get_result(Commonality.MOST_COMMON)}")
    print(f"Part two: {get_result(Commonality.LEAST_COMMON)}")
