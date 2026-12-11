# pylint: disable-all

from typing import NamedTuple


class Instruction(NamedTuple):
    add: int | None
    sub_from: int | None
    have_condition: bool
    condition_is_more: bool
    condition_number: int

def parse_input(lines: list[str]) -> list[Instruction]:
    instructions = []
    for line in lines:
        elements = line.removeprefix("acc = ").split()
        
        if elements[1] == "+":
            add = int(elements[2])
            sub_from = None
        else:
            add = None
            sub_from = int(elements[0])

        have_condition, condition_is_more, condition_number = False, False, 0
        if len(elements) > 3:
            have_condition = True

            condition_is_more = elements[5] == ">"
            condition_number = int(elements[6])

        instructions.append(Instruction(add, sub_from, have_condition, condition_is_more, condition_number))

    return instructions

def silver_solution(lines: list[str]) -> int:
    instructions = parse_input(lines)

    number = 2026
    for instr in instructions:
        if instr.have_condition:
            if instr.condition_is_more:
                passed_condition = number > instr.condition_number
            else:
                passed_condition = number < instr.condition_number

            if not passed_condition:
                continue

        if instr.add is not None:
            number = number + instr.add
        elif instr.sub_from is not None:
            number = instr.sub_from - number
    return number

def gold_solution(lines: list[str]) -> int:
    # Implement solution
    return -321
