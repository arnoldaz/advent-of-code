import re
from z3 import ArithRef, Real, Solver
from utils.list import remove_list_indexes
from utils.point2d import Point2d

def parse_input(lines: list[str]) -> tuple[list[tuple[str, int, int]], list[tuple[str, int, int, str]], list[tuple[str, str, str]]]:
    at_format = r"([A-Z]+) is at (\d+),(\d+)"
    from_format = r"([A-Z]+) is ((?:\+|-)\d+),((?:\+|-)\d+) from ([A-Z]+)"
    between_format = r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)"

    at_list: list[tuple[str, int, int]] = []
    from_list: list[tuple[str, int, int, str]] = []
    between_list: list[tuple[str, str, str]] = []

    for line in lines:
        match = re.match(at_format, line)
        if match:
            name = match.group(1)
            x_coord = int(match.group(2))
            y_coord = int(match.group(3))
            at_list.append((name, x_coord, y_coord))
            continue

        match = re.match(from_format, line)
        if match:
            name = match.group(1)
            x_diff = int(match.group(2))
            y_diff = int(match.group(3))
            from_name = match.group(4)
            from_list.append((name, x_diff, y_diff, from_name))
            continue

        match = re.match(between_format, line)
        if match:
            name = match.group(1)
            between_start = match.group(2)
            between_end = match.group(3)
            between_list.append((name, between_start, between_end))
            continue

        raise ValueError(f"Failed to parse '{line}'")

    return at_list, from_list, between_list

def generate_neato_dot_file(at_list: list[tuple[str, int, int]], from_list: list[tuple[str, int, int, str]], between_list: list[tuple[str, str, str]]) -> None:
    # Use command "neato -Tpng -o temp/input-2026-7.png temp/input-2026-7.dot" to generate image afterwards
    with open("temp/input-2026-7.dot", "w", encoding="utf-8") as file:
        file.write("digraph connections {\n")
        file.write("    graph [ratio=1, normalize=true, overlap=false];\n")
        file.write("    node [ shape=box, fixedsize=true, width=0.8, height=0.8, style=filled, fontsize=10 ];\n")

        for name, _, _ in at_list:
            file.write(f'    "{name}" [fillcolor="lightblue"];\n')

        file.write('    "X" [fillcolor="red"];\n')
        file.write('    "SHOVEL" [fillcolor="red"];\n')

        for name, _, _, from_name in from_list:
            file.write(f"    {from_name} -> {name}\n")

        for name, start, end in between_list:
            file.write(f"    {start} -> {name}\n")
            file.write(f"    {end} -> {name}\n")

        file.write("}\n")

def silver_solution(lines: list[str]) -> str:
    at_list, from_list, between_list = parse_input(lines)
    # generate_neato_dot_file(at_list, from_list, between_list)

    instruction_map: dict[str, Point2d] = {}
    for name, x, y in at_list:
        instruction_map[name] = Point2d(x, y)

    while "SHOVEL" not in instruction_map:
        remove_indexes: list[int] = []
        for i, (name, start, end) in enumerate(between_list):
            if start in instruction_map and end in instruction_map:
                start_pos, end_pos = instruction_map[start], instruction_map[end]
                instruction_map[name] = (start_pos + end_pos) // 2
                remove_indexes.append(i)

        remove_list_indexes(between_list, remove_indexes)

        remove_indexes: list[int] = []
        for i, (name, x_diff, y_diff, from_name) in enumerate(from_list):
            if from_name in instruction_map:
                instruction_map[name] = instruction_map[from_name] + Point2d(x_diff, y_diff)
                remove_indexes.append(i)

        remove_list_indexes(from_list, remove_indexes)

    showel = instruction_map["SHOVEL"]
    return f"{showel.x},{showel.y}"

def gold_solution(lines: list[str]) -> str:
    at_list, from_list, between_list = parse_input(lines)

    solver = Solver()

    # Need to cache the variables since they have to be reused for multiple equations
    variables: dict[str, ArithRef] = {}
    def get_var(name: str):
        x = variables.setdefault(f"{name}_x", Real(f"{name}_x"))
        y = variables.setdefault(f"{name}_y", Real(f"{name}_y"))
        return x, y

    for name, x, y in at_list:
        name_x, name_y = get_var(name)
        solver.add(name_x == x, name_y == y)

    for name, x_diff, y_diff, from_name in from_list:
        name_x, name_y = get_var(name)
        from_x, from_y = get_var(from_name)
        solver.add(name_x == from_x + x_diff, name_y == from_y + y_diff)

    for name, start, end in between_list:
        name_x, name_y = get_var(name)
        start_x, start_y = get_var(start)
        end_x, end_y = get_var(end)
        solver.add(name_x == (start_x + end_x) / 2, name_y == (start_y + end_y) / 2)

    solver.check()
    model = solver.model()

    x, y = get_var("X")
    return f"{model[x]},{model[y]}"
