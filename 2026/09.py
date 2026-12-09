# pylint: disable-all

from utils.grid import Grid
from utils.point2d import Direction2d


def parse_input(lines: list[str]) -> None:
    pass

def silver_solution(lines: list[str]) -> int:
    grid = Grid[str](lines)
    
    grid.print()
    print("===")
    grid.add_border("#")
    grid.print()
    print("===")
    
    block_mapping = {
        frozenset((Direction2d.UP, Direction2d.LEFT)): "F",
        frozenset((Direction2d.UP, Direction2d.RIGHT)): "7",
        frozenset((Direction2d.DOWN, Direction2d.LEFT)): "L",
        frozenset((Direction2d.DOWN, Direction2d.RIGHT)): "J",
        frozenset((Direction2d.LEFT, Direction2d.RIGHT)): "|",
        frozenset((Direction2d.UP, Direction2d.DOWN)): "-",
    }
    
    connect_mapping = {
        frozenset((Direction2d.UP, Direction2d.LEFT)): "J",
        frozenset((Direction2d.UP, Direction2d.RIGHT)): "L",
        frozenset((Direction2d.DOWN, Direction2d.LEFT)): "7",
        frozenset((Direction2d.DOWN, Direction2d.RIGHT)): "F",
        frozenset((Direction2d.LEFT, Direction2d.RIGHT)): "-",
        frozenset((Direction2d.UP, Direction2d.DOWN)): "|",
    }
    
    def connects(direction: Direction2d, symbol: str) -> bool:
        match direction:
            case Direction2d.UP if symbol in ("|", "7", "F"):
                return True
            case Direction2d.DOWN if symbol in ("|", "L", "J"):
                return True
            case Direction2d.LEFT if symbol in ("-", "F", "L"):
                return True
            case Direction2d.RIGHT if symbol in ("-", "J", "7"):
                return True
            case _:
                return False
                
    changed = True
    while changed:
        changed = False
        for point, symbol in grid.iterate():
            if symbol != ".":
                continue
            
            total_neighbors: set[Direction2d] = set()
            connected_neighbors: set[Direction2d] = set()
            for neighbor, direction in grid.get_neighbors_with_directions(point):
                neighbor_symbol = grid.get_symbol(neighbor)
                if neighbor_symbol == ".":
                    continue
                
                can_connect = connects(direction, neighbor_symbol)
                if can_connect:
                    connected_neighbors.add(direction)
                    
                total_neighbors.add(direction)

            if len(connected_neighbors) == 2:
                connected_neighbor_list = list(connected_neighbors)
                new_char = connect_mapping[frozenset((connected_neighbor_list[0], connected_neighbor_list[1]))]
                grid.set_symbol(point, new_char)
                changed = True
                continue
            
            if len(total_neighbors) - len(connected_neighbors) == 2:
                blocked_neighbor_list = list(total_neighbors - connected_neighbors)
                new_char = block_mapping[frozenset((blocked_neighbor_list[0], blocked_neighbor_list[1]))]
                grid.set_symbol(point, new_char)
                changed = True
                continue
        
    
    print("===")
    grid.print()
    print("===")
    grid.remove_border()
    grid.print()
    
    timer = 0
    for point, symbol in grid.iterate():
        match symbol:
            case "|":
                symbol_timer = 2
            case "-":
                symbol_timer = 3
            case "F":
                symbol_timer = 5
            case "7":
                symbol_timer = 7
            case "L":
                symbol_timer = 11
            case "J":
                symbol_timer = 13
            case _:
                symbol_timer = 0
        
        timer += symbol_timer * (1 + point.x * 1000 + point.y)
        
    return timer

def gold_solution(lines: list[str]) -> int:
    # Implement solution
    return -321
