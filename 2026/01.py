# pylint: disable-all

def parse_input(lines: list[str]) -> None:
    pass

def silver_solution(lines: list[str]) -> int:

    number_map: dict[int, int] = {}
    for line in lines:
        number = int(line)
        if number in number_map:
            number_map[number] += 1
        else:
            number_map[number] = 1

    sorted_map = sorted(number_map.items(), key=lambda x: x[1], reverse=True)

    return sorted_map[0][0] * sorted_map[1][0] * sorted_map[2][0]

def gold_solution(lines: list[str]) -> int:

    number_map: dict[int, int] = {}
    for line in lines:
        number = int(line)
        if number in number_map:
            number_map[number] += 1
        else:
            number_map[number] = 1

    sorted_map = sorted(number_map.items(), key=lambda x: x[1], reverse=False)

    return sorted_map[0][0] * sorted_map[1][0] * sorted_map[2][0]
