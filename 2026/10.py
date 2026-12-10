# pylint: disable-all

import queue

from utils.grid import Grid
from utils.point2d import Point2d


def parse_input(lines: list[str]) -> list[Grid[str]]:
    grids: list[Grid[str]] = []
    current_rows: list[str] = []

    for line in lines:
        if not line.strip():
            if current_rows:
                grids.append(Grid[str](current_rows))
                current_rows = []
        else:
            current_rows.append(line)

    if current_rows:
        grids.append(Grid[str](current_rows))

    return grids

def get_paths_bfs(grid: Grid[str], start: Point2d, ends: set[Point2d]):
    frontier = queue.Queue[tuple[Point2d, list[Point2d]]]()
    frontier.put((start, []))
    all_paths: list[list[Point2d]] = []

    while not frontier.empty():
        current, path = frontier.get()
        for neighbor in grid.get_neighbors(current):
            neighbor_symbol = grid.get_symbol(neighbor)
            if neighbor_symbol in (".", "S") and neighbor not in path:
                new_path = path + [neighbor]
                if neighbor in ends:
                    all_paths.append(new_path)
                else:
                    frontier.put((neighbor, new_path))

    return all_paths

def silver_solution(lines: list[str]) -> int:
    grids = parse_input(lines)

    final_score = 1
    for grid in grids:
        total_lengths = 0
        starts = grid.find_all_character_instances("@")
        ends = grid.find_all_character_instances("S")
        for start in starts:
            paths = get_paths_bfs(grid, start, set(ends))
            shortest_path = min(paths, key=len)

            total_lengths += len(shortest_path)

        final_score *= total_lengths

    return final_score

def gold_solution(lines: list[str]) -> int:
    # Implement solution
    return -321
