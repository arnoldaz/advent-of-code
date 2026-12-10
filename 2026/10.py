# pylint: disable-all

from itertools import product
import queue

from utils.grid import Grid
from utils.point2d import Direction2d, Point2d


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

def get_paths_bfs_gold_wtf(grid: Grid[str], starts: tuple[Point2d, ...], ends: set[Point2d]):
    frontier = queue.Queue[tuple[tuple[Point2d, ...], int]]()
    frontier.put((starts, 0))
    
    visited_positions: set[tuple[Point2d, ...]] = set()

    def all_finish(positions: tuple[Point2d, ...]) -> bool:
        return all(pos in ends for pos in positions)

    while not frontier.empty():
        current_positions, path_len = frontier.get()
        visited_positions.add(current_positions)

        valid_neighbors: list[list[Point2d]] = []
        for position in current_positions:
            valid_neighbors.append([neighbor for neighbor in grid.get_neighbors(position) if grid.get_symbol(neighbor) in (".", "S", "@")])

        for next_positions in product(*valid_neighbors):
            if all_finish(next_positions):
                return path_len + 1
            
            # print(f"in progress {frontier.qsize()=} {path_len=} {current_positions=} {len(visited_positions)=} {next_positions=}")
            if next_positions in visited_positions:
                continue
            
            frontier.put((next_positions, path_len + 1))
               
        # [ 
        # [L, R]
        # [R, U]
        # [D]
        # [L, R, U, D]
        # ]
        
    return -1

def get_paths_bfs_gold(grid: Grid[str], starts: tuple[Point2d, ...], ends: set[Point2d]):
    frontier = queue.Queue[tuple[tuple[Point2d, ...], int]]()
    frontier.put((starts, 0))
    
    visited_positions: set[tuple[Point2d, ...]] = set()

    def all_finish(positions: tuple[Point2d, ...]) -> bool:
        return all(pos in ends for pos in positions)

    max_len = 0
    while not frontier.empty():
        current_positions, path_len = frontier.get()
    
        if path_len > max_len:
            print(f"{path_len=}")
            max_len = path_len
    
        if current_positions in visited_positions:
            continue
        visited_positions.add(current_positions)
        # print(f"in progress {frontier.qsize()=} {path_len=} {current_positions=} {len(visited_positions)=}")


        for direction in Direction2d.get_all_directions():
            next_positions: list[Point2d] = []
            for position in current_positions:
                new_position = position + direction
                if grid.get_symbol(new_position) in (".", "S", "@"):
                    next_positions.append(new_position)
                else:
                    next_positions.append(position)

            next_positions_tuple = (*next_positions,)

            if all_finish(next_positions_tuple):
                return path_len + 1

            if next_positions_tuple in visited_positions:
                continue
            
            frontier.put((next_positions_tuple, path_len + 1))
               
        # [ 
        # [L, R]
        # [R, U]
        # [D]
        # [L, R, U, D]
        # ]
        
    return -1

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
    grids = parse_input(lines)

    final_score = 1
    for grid in grids:
        total_lengths = 0
        starts = grid.find_all_character_instances("@")
        ends = grid.find_all_character_instances("S")
        
        shortest_path = get_paths_bfs_gold(grid, (*starts,), set(ends))
        print(f"{shortest_path=}")

        total_lengths += shortest_path

        final_score *= total_lengths

    return final_score


# 37
# X
# 30
# 76
# 533
# if 24 -> 37*24*30*76*533= 1079133120 -> too low
# if 27 -> 37*27*30*76*533= 1214024760 -> correct