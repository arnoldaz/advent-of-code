# pylint: disable-all

import math
import sys
from typing import NamedTuple

from utils.ranges import Range, SplitMode


class Instruction(NamedTuple):
    add: int | None
    sub_from: int | None
    have_condition: bool
    condition_is_more: bool
    condition_number: int
    representation: str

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

        instructions.append(Instruction(add, sub_from, have_condition, condition_is_more, condition_number, line))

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

def gold_solution_SLOW(lines: list[str]) -> int:
    instructions = parse_input(lines)
    
    valid_numbers = { 2026 }
    
    def perform_instruction(number: int, instr: Instruction) -> int:
        if instr.add is not None:
            return number - instr.add
        elif instr.sub_from is not None:
            return instr.sub_from - number
        
        return sys.maxsize
    
    for instr in instructions[::-1][:10]:
        print(f"{instr.representation=} {len(valid_numbers)=}")

        new_valid_numbers = set()
        for number in valid_numbers:
            if instr.have_condition:
                new_number = perform_instruction(number, instr)
                # print(f"considering {new_number=} and {number=}")
                
                if instr.condition_is_more:
                    passed_condition_1 = new_number > instr.condition_number
                    passed_condition_2 = number <= instr.condition_number
                else:
                    passed_condition_1 = new_number < instr.condition_number
                    passed_condition_2 = number >= instr.condition_number

                if passed_condition_1:
                    new_valid_numbers.add(new_number)
                if passed_condition_2:
                    new_valid_numbers.add(number)
            else:
                new_valid_numbers.add(perform_instruction(number, instr))
            print(f"{number=} {new_valid_numbers=}")
        print(f"============================== {number=} {new_valid_numbers=}")
        valid_numbers = new_valid_numbers

    # print(len(valid_numbers))
    
    return len(valid_numbers)

def gold_solution(lines: list[str]) -> int:
    instructions = parse_input(lines)
    
    valid_number_ranges = [Range(2026, 2026)]
    
    def perform_instruction(range: Range, instr: Instruction) -> Range:
        if instr.add is not None:
            return Range(range.start - instr.add, range.end - instr.add)
        elif instr.sub_from is not None:
            a = instr.sub_from - range.start
            b = instr.sub_from - range.end
            return Range(min(a,b), max(a,b))
            
            # return Range(instr.sub_from - range.start, instr.sub_from - range.end)
        
        raise "asdjkashdkjsa" # type: ignore
    
    for instr in instructions[::-1]:
        # print(f"{instr.representation=} {len(valid_number_ranges)=}")

        new_valid_number_ranges: list[Range] = []
        for number_range in valid_number_ranges:
            if instr.have_condition:
                new_number_range = perform_instruction(number_range, instr)
                
                if instr.condition_is_more:
                    # if condition is more, modified only passes if condition is true
                    if new_number_range.start <= instr.condition_number <= new_number_range.end:
                        new_range_less_eq, new_range_more = new_number_range.split_range(instr.condition_number, SplitMode.INCLUDE_LEFT)
                        new_valid_number_ranges.append(new_range_more)
                    else:
                        passed_condition = new_number_range.start > instr.condition_number
                        if passed_condition:
                            new_valid_number_ranges.append(new_number_range)
                    # if condition is more, original only passes if condition is false (less eq) otherwise it would be modified
                    if number_range.start <= instr.condition_number <= number_range.end:
                        range_less_eq, range_more = number_range.split_range(instr.condition_number, SplitMode.INCLUDE_LEFT)
                        new_valid_number_ranges.append(range_less_eq)
                    else:
                        passed_condition = number_range.end < instr.condition_number
                        if passed_condition:
                            new_valid_number_ranges.append(number_range)
                else:
                    # if condition is less, modified only passes if condition is true (less)
                    if new_number_range.start <= instr.condition_number <= new_number_range.end:
                        new_range_less, new_range_more_eq = new_number_range.split_range(instr.condition_number, SplitMode.INCLUDE_RIGHT)
                        new_valid_number_ranges.append(new_range_less)
                    else:
                        passed_condition = new_number_range.end < instr.condition_number
                        if passed_condition:
                            new_valid_number_ranges.append(new_number_range)
                    # if condition is less, original only passes if condition is false (more eq) otherwise it would be modified
                    if number_range.start <= instr.condition_number <= number_range.end:
                        range_less, range_more_eq = number_range.split_range(instr.condition_number, SplitMode.INCLUDE_RIGHT)
                        new_valid_number_ranges.append(range_more_eq)
                    else:
                        passed_condition = number_range.start > instr.condition_number
                        if passed_condition:
                            new_valid_number_ranges.append(number_range)
            else:
                new_valid_number_ranges.append(perform_instruction(number_range, instr))
            # print(f"{number_range=} {new_valid_number_ranges=}")
        valid_number_ranges = Range.combine_ranges(new_valid_number_ranges)
        # print(f"============================== {valid_number_ranges}")

    # print(len(valid_numbers))
    
    # print(valid_number_ranges)
    
    return sum(range.count() for range in valid_number_ranges)
