from typing import NamedTuple
from utils.ranges import Range, SplitMode

class Instruction(NamedTuple):
    is_add: bool
    number: int

    has_condition: bool
    condition_is_more: bool
    condition_number: int

def parse_input(lines: list[str]) -> list[Instruction]:
    instructions = []
    for line in lines:
        operand1, operation, operand2, *if_condition = line.removeprefix("acc = ").split()

        if operation == "+":
            is_add = True
            number = int(operand2)
        else:
            is_add = False
            number = int(operand1)

        has_condition, condition_is_more, condition_number = False, False, 0
        if if_condition:
            _, _, operation, operand2 = if_condition
            has_condition = True
            condition_is_more = operation == ">"
            condition_number = int(operand2)

        instructions.append(Instruction(is_add, number, has_condition, condition_is_more, condition_number))

    return instructions

def silver_solution(lines: list[str]) -> int:
    instructions = parse_input(lines)

    number = 2026
    for instr in instructions:
        if instr.has_condition:
            if instr.condition_is_more:
                does_number_pass = number > instr.condition_number
            else:
                does_number_pass = number < instr.condition_number

            if not does_number_pass:
                continue

        if instr.is_add:
            number = number + instr.number
        else:
            number = instr.number - number

    return number

def gold_solution(lines: list[str]) -> int:
    instructions = parse_input(lines)

    valid_ranges = [Range(2026, 2026)]

    def perform_instruction(number_range: Range, instr: Instruction) -> Range:
        if instr.is_add:
            return Range(number_range.start - instr.number, number_range.end - instr.number)

        # Since end is always higher than start, subtracting it from same number switches their order, so need to switch it back
        return Range(instr.number - number_range.end, instr.number - number_range.start)

    for instr in instructions[::-1]:
        new_valid_ranges: list[Range] = []
        for number_range in valid_ranges:
            if not instr.has_condition:
                new_valid_ranges.append(perform_instruction(number_range, instr))
                continue

            modified_number_range = perform_instruction(number_range, instr)

            if instr.condition_is_more:
                # Modified range only passes if condition is true, so only valid range is when it's more than condition number
                if modified_number_range.start <= instr.condition_number <= modified_number_range.end:
                    _new_range_less_eq, new_range_more = modified_number_range.split_range(instr.condition_number, SplitMode.INCLUDE_LEFT)
                    new_valid_ranges.append(new_range_more)
                elif modified_number_range.start > instr.condition_number:
                    new_valid_ranges.append(modified_number_range)

                # Original range only passes if condition is false, so only valid range is when it's less or equal to condition number
                if number_range.start <= instr.condition_number <= number_range.end:
                    range_less_eq, _range_more = number_range.split_range(instr.condition_number, SplitMode.INCLUDE_LEFT)
                    new_valid_ranges.append(range_less_eq)
                elif number_range.end < instr.condition_number:
                    new_valid_ranges.append(number_range)
            else:
                # Modified range only passes if condition is true, so only valid range is when it's less than condition number
                if modified_number_range.start <= instr.condition_number <= modified_number_range.end:
                    new_range_less, _new_range_more_eq = modified_number_range.split_range(instr.condition_number, SplitMode.INCLUDE_RIGHT)
                    new_valid_ranges.append(new_range_less)
                elif modified_number_range.end < instr.condition_number:
                    new_valid_ranges.append(modified_number_range)

                # Original range only passes if condition is false, so only valid range is when it's more or equal to condition number
                if number_range.start <= instr.condition_number <= number_range.end:
                    _range_less, range_more_eq = number_range.split_range(instr.condition_number, SplitMode.INCLUDE_RIGHT)
                    new_valid_ranges.append(range_more_eq)
                elif number_range.start > instr.condition_number:
                    new_valid_ranges.append(number_range)

        valid_ranges = Range.combine_ranges(new_valid_ranges)

    return sum(range.count() for range in valid_ranges)
