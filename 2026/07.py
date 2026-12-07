# pylint: disable-all

import re

from utils.list import remove_list_indexes
from utils.point2d import Point2d


def parse_input(lines: list[str]):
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

        raise Exception(f"Failed to parse '{line}'")

    return at_list, from_list, between_list

def silver_solution(lines: list[str]) -> str:
    at_list, from_list, between_list = parse_input(lines)

    # Use command "neato -Tpng -o temp/input-2026-7.png temp/input-2026-7.dot" to generate image afterwards
    # with open("temp/input-2026-7.dot", "w", encoding="utf-8") as file:
    #     file.write("digraph connections {\n")
    #     file.write("    graph [ratio=1, normalize=true, overlap=false];\n")
    #     file.write("    node [ shape=box, fixedsize=true, width=0.8, height=0.8, style=filled, fontsize=10 ];\n")

    #     for name, x, y in at_list:
    #         file.write(f'    "{name}" [fillcolor="lightblue"];\n')

    #     file.write(f'    "X" [fillcolor="red"];\n')
    #     file.write(f'    "SHOVEL" [fillcolor="red"];\n')

    #     for name, x_diff, y_diff, from_name in from_list:
    #         file.write(f"    {from_name} -> {name}\n")

    #     for name, start, end in between_list:
    #         file.write(f"    {start} -> {name}\n")
    #         file.write(f"    {end} -> {name}\n")

    #     file.write("}\n")

    # print(at_list)
    # print(from_list)
    # print(between_list)

    instruction_map: dict[str, Point2d] = {}
    for name, x, y in at_list:
        instruction_map[name] = Point2d(x, y)

    while "SHOVEL" not in instruction_map:
        print(f"{len(between_list)=} {len(from_list)=}")
        remove_indexes: list[int] = []
        for i, (name, start, end) in enumerate(between_list):
            if start in instruction_map and end in instruction_map:
                start_pos, end_pos = instruction_map[start], instruction_map[end]
                instruction_map[name] = start_pos.midpoint(end_pos)
                remove_indexes.append(i)

        remove_list_indexes(between_list, remove_indexes)

        remove_indexes: list[int] = []
        for i, (name, x_diff, y_diff, from_name) in enumerate(from_list):
            if from_name in instruction_map:
                instruction_map[name] = instruction_map[from_name] + Point2d(x_diff, y_diff)
                remove_indexes.append(i)

        remove_list_indexes(from_list, remove_indexes)

    showel = instruction_map["SHOVEL"]

    # print(instruction_map)

    return f"{showel.x},{showel.y}"

def gold_solution(lines: list[str]) -> str:
    at_list, from_list, between_list = parse_input(lines)

    # neato -Tpng -o temp/input-2026-7-2.png temp/input-2026-7.dot-2
    file = open("temp/input-2026-7-2.dot", "w", encoding="utf-8")
    file.write("digraph connections {\n")
    file.write("    graph [ratio=1, normalize=true, overlap=false];\n")
    file.write("    node [ shape=box, fixedsize=true, width=0.8, height=0.8, style=filled, fontsize=10 ];\n")

    for name, x, y in at_list:
        file.write(f'    "{name}" [fillcolor="lightblue"];\n')

    file.write(f'    "X" [fillcolor="red"];\n')
    file.write(f'    "SHOVEL" [fillcolor="red"];\n')


    for name, x_diff, y_diff, from_name in from_list:
        file.write(f"    {from_name} -> {name}\n")

    for name, start, end in between_list:
        file.write(f"    {start} -> {name}\n")
        file.write(f"    {end} -> {name}\n")

    

    # return ""

    print(len(at_list))
    print(len(from_list))
    print(len(between_list))

    instruction_map: dict[str, Point2d] = {}
    for name, x, y in at_list:
        instruction_map[name] = Point2d(x, y)

    last_between, last_from = 0, 0
    while last_between != len(between_list) or last_from != len(from_list):
        print(f"{len(between_list)=} {len(from_list)=}")
        last_between, last_from = len(between_list), len(from_list)
        remove_indexes: list[int] = []
        for i, (name, start, end) in enumerate(between_list):
            if start in instruction_map and end in instruction_map:
                start_pos, end_pos = instruction_map[start], instruction_map[end]
                instruction_map[name] = start_pos.midpoint(end_pos)
                remove_indexes.append(i)
                continue

            if start in instruction_map and name in instruction_map:
                start_pos = instruction_map[start]
                name_pos = instruction_map[name]
                instruction_map[end] = start_pos.opposite(name_pos)
                remove_indexes.append(i)
                continue

            if end in instruction_map and name in instruction_map:
                end_pos = instruction_map[end]
                name_pos = instruction_map[name]
                instruction_map[start] = end_pos.opposite(name_pos)
                remove_indexes.append(i)
                continue

        remove_list_indexes(between_list, remove_indexes)

        remove_indexes: list[int] = []
        for i, (name, x_diff, y_diff, from_name) in enumerate(from_list):
            if from_name in instruction_map:
                instruction_map[name] = instruction_map[from_name] + Point2d(x_diff, y_diff)
                remove_indexes.append(i)
                continue

            if name in instruction_map and from_name not in instruction_map:
                instruction_map[from_name] = instruction_map[name] - Point2d(x_diff, y_diff)
                remove_indexes.append(i)
                continue


        remove_list_indexes(from_list, remove_indexes)

    print(f"{len(between_list)=} {len(from_list)=}")
    print(f"BIG NUMBER: {len(instruction_map)=}")

    for name in instruction_map:
        file.write(f'    "{name}" [fillcolor="lightblue"];\n')

    # file.write(f'    "X" [fillcolor="red"];\n')
    # file.write(f'    "SHOVEL" [fillcolor="red"];\n')

    file.write("}\n")
    file.close()

    return "1"

    showel = instruction_map["X"]

    return f"{showel.x},{showel.y}"
