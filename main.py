import typing as t
import argparse
import importlib


SOLUTIONS: dict[int, str] = {
    1: "solutions.day_1.solution",
    2: "solutions.day_2.solution",
}


def main(day: int):
    try:
        solution_module = importlib.import_module(SOLUTIONS[day])
    except KeyError:
        raise RuntimeError(f"Solution for day {day} not yet implemented")
    except ImportError:
        raise RuntimeError(f"Failed to import solution for day {day}")
    
    try:
        solution_module.main()
    except Exception as e:
        raise RuntimeError(f"Solution for day {day} errored") from e


if __name__ == "__main__":

    parser = argparse.ArgumentParser(prog="Advent of code 2026")
    parser.add_argument("day", nargs=1, type=int)
    args = parser.parse_args()

    main(args.day[0])
