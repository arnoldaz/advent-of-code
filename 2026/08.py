# pylint: disable-all

def parse_input(lines: list[str]) -> tuple[str, int, int]:
    seed = lines[0].removeprefix("Seed: ")
    password_start = int(lines[1].removeprefix("Password start: "))
    password_length = int(lines[2].removeprefix("Password length: "))

    return seed, password_start, password_length

def silver_solution(lines: list[str]) -> str:
    seed, password_start, password_length = parse_input(lines)

    i = 0
    while len(seed) < password_start + password_length:
        seed += seed[i:i+i+1][::-1]
        i += 1
    
    return seed[password_start-1:password_start+password_length-1]

def gold_solution(lines: list[str]) -> int:
    # Implement solution
    return -321



