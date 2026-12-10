from utils.grid import Grid
from utils.string import split_into_chunks

def calculate_shortest_instruction_count(barcode: str) -> int:
    for n in range(1, len(barcode) + 1):
        chunks = split_into_chunks(barcode, n)
        grid = Grid[str](chunks)
        columns = grid.get_columns("?")

        if all(len(set(column) - {"?"}) <= 1 for column in columns):
            return n

    return -1

def silver_solution(lines: list[str]) -> int:
    return sum(calculate_shortest_instruction_count(line) for line in lines)

def gold_solution(lines: list[str]) -> int:
    return calculate_shortest_instruction_count("".join(lines))
