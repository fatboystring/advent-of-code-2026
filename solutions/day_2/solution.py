import enum
import os


CURRENT_DIR = os.path.realpath(os.path.dirname(__file__))


class Waypoint(enum.StrEnum):
    O = enum.auto()
    Y = enum.auto()
    G = enum.auto()
    B = enum.auto()
    V = enum.auto()
    R = enum.auto()

    def distance_to(self, other_waypoint: Waypoint) -> int:
        """
        Calculate the distance between 2 waypoints.

        :param other_waypoint: Waypoint to travel to
        :return: int - distance to next waypoint 
        """
        start = self.numerical_value
        end = (
            other_waypoint.numerical_value 
            if other_waypoint.numerical_value > start 
            else other_waypoint.numerical_value + len(list(self.__class__))
        )
        return end - start

    @property
    def numerical_value(self) -> int:
        """
        Each waypoint should have a numerical value that we can use
        to determine distances between 2 different waypoints.

        :return: int - numerical value for the waypoint
        """
        match self:
            case Waypoint.R:
                return 1
            case Waypoint.O:
                return 2
            case Waypoint.Y:
                return 3
            case Waypoint.G:
                return 4
            case Waypoint.B:
                return 5
            case Waypoint.V:
                return 6
            case _:
                raise Exception(f"Missing numerical value for Waypoint {self}")


def solution_one(waypoints: list[str]) -> int:
    """
    Find the cumulative distance of travel between all defined waypoints.

    :param waypoints: list of waypoints expressed as strings
    :return: int - distance of travel
    """
    distance = 0
    current_waypoint = Waypoint.R
    for waypoint in waypoints:
        next_waypoint = Waypoint(waypoint)
        distance += current_waypoint.distance_to(next_waypoint)
        current_waypoint = next_waypoint

    return distance


def solution_two(waypoints: list[str]):
    """
    Find the distance of travel between all waypoints if waypoints are reordered to maximise distance of travel.

    :param waypoints: list of waypoints expressed as strings
    :return: int - distance of travel
    """
    def sort(item):
        numerical_value = Waypoint(item).numerical_value
        return numerical_value if numerical_value > 1 else len(list(Waypoint)) + 1

    return solution_one(sorted(waypoints, key=sort, reverse=True))


def main() -> None:
    """
    Main entrypoint for day 2 of the advent of code solution.
    """
    # Load the puzzle input from the file system and convert it
    # to a list of items - one item per line.
    puzzle_input = os.path.join(CURRENT_DIR, "puzzle_input.txt")
    with open(puzzle_input, "rt") as f:
        puzzle_content = list(f.read())

    print(f"Part one: {solution_one(puzzle_content)}")
    print(f"Part two: {solution_two(puzzle_content)}")
