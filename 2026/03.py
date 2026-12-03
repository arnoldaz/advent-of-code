# pylint: disable-all

from utils.grid import Grid
from utils.point2d import Point2d


def parse_input(lines: list[str]) -> None:
    pass

def silver_solution(lines: list[str]) -> int:
    grid = Grid(lines)
    squares = 0

    cached_squares = set()

    for point1, symbol1 in grid.iterate():
        for point2, symbol2 in grid.iterate():
            if symbol1 != "#":
                continue
            if point2.x == point1.x or point2.y == point1.y:
                continue
            if symbol2 != "#":
                continue
            if point2.x < point1.x and point2.y < point1.y:
                continue
            if point2.x - point1.x != point2.y - point1.y:
                continue

            other_point1 = Point2d(point1.x, point2.y)
            other_point2 = Point2d(point2.x, point1.y)
            other_symbol1 = grid.get_symbol(other_point1)
            other_symbol2 = grid.get_symbol(other_point2)
            if other_symbol1 == "#" and other_symbol2 == "#":
                new_set = set([point1, point2, other_point1, other_point2])
                if new_set in cached_squares:
                    continue

                print(f"Found square: {point1}, {point2}, {other_point1}, {other_point2}")
                cached_squares.add(frozenset(new_set))
                squares += 1
            

    return squares

def gold_solution(lines: list[str]) -> int:
    # Implement solution
    return -321
