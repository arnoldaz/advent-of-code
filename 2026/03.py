from utils.grid import Grid
from utils.point2d import Point2d

def silver_solution(lines: list[str]) -> int:
    grid = Grid(lines)

    squares = 0
    trees = set(grid.find_all_character_instances("#"))
    for point1 in trees:
        for point2 in trees:
            if point1 == point2 or point2.x < point1.x or point1.y != point2.y:
                continue

            diff = point2.x - point1.x

            point3 = point2 + Point2d(0, diff)
            point4 = point3 + Point2d(-diff, 0)

            if point3 in trees and point4 in trees:
                squares += 1

    return squares


def gold_solution(lines: list[str]) -> int:
    grid = Grid(lines)

    squares = 0
    trees = set(grid.find_all_character_instances("#"))
    for point1 in trees:
        for point2 in trees:
            if point1 == point2 or point2.x < point1.x or point2.y <= point1.y:
                continue

            diff = point2 - point1

            point3 = point2 + Point2d(-diff.y, diff.x)
            point4 = point3 + Point2d(-diff.x, -diff.y)

            if point3 in trees and point4 in trees:
                squares += 1

    return squares
