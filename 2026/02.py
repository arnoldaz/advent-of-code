def silver_solution(lines: list[str]) -> int:
    program = lines[0]
    path_map = { "r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5 }

    path_traveled = 0
    current_position = 0

    for move in program:
        next_position = path_map[move]
        if next_position > current_position:
            path_traveled += next_position - current_position
        else:
            path_traveled += len(path_map) - current_position + next_position

        current_position = next_position

    return path_traveled

def gold_solution(lines: list[str]) -> int:
    program = lines[0]

    final_move_map = { "r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5 }
    loss = next(final_move_map[char] for char in "oygbvr" if char in program)

    return len(program) * 6 - loss
