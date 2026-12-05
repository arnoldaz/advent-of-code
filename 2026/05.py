# pylint: disable-all

from functools import cache
from itertools import permutations, product
from typing import Callable


def parse_input(lines: list[str]) -> list[Callable]:
    buttons = lines[0].split()
    buttons = [x.removeprefix("[").removesuffix("]") for x in buttons]
    
    func_list: list[Callable] = []
    for button in buttons:
        if button == "bksp":
            func_list.append(lambda x: backspace(x))
        elif button == "oct":
            func_list.append(lambda x: octal(x))
        elif "->" in button:
            left, right = button.split("->")
            func_list.append(lambda x, left=int(left), right=int(right): replace_value(x, left, right))
        elif "/" in button:
            num1 = int(button.removeprefix("/"))
            func_list.append(lambda x, num1=num1: x // num1)
        elif "*" in button:
            num2 = int(button.removeprefix("*"))
            func_list.append(lambda x, num2=num2: x * num2)
        else:
            f = int(button)
            func_list.append(lambda x, f=f: x * 10 + f)
            
    return func_list


def backspace(number: int) -> int:
    return number // 10

def octal(number: int) -> int:
    final_number = 0
    mult = 0

    while number > 0:
        final_number += (number % 8) * (10 ** mult)
        number //= 8
        mult += 1
        
    return final_number

def replace_value(number: int, number_from: int, number_to: int) -> int:
    final_number = 0
    mult = 0
    
    
    if number == number_from:
        return number_to
    
    while number > 0:
        digit = number % 10
        digit_to_use = number_to if digit == number_from else digit
        final_number += digit_to_use * (10 ** mult)
        number //= 10
        mult += 1

    return final_number

def silver_solution(lines: list[str]) -> int:
    func_list = parse_input(lines)
        
    final_numbers = set()
    
    # for i in range(7):
    #     print(":))) ", i)
    #     for x in product(func_list, repeat=i):
    #         current = 0
    #         for y in x:
    #             new_current = y(current)
    #             if len(str(new_current)) <= 4:
    #                 current = new_current
    #         final_numbers.add(current)

        
    for x, y, z in product(func_list, repeat=3):
        final_numbers.add(x(y(z(0))))
    
    for x, y in product(func_list, repeat=2):
        final_numbers.add(x(y(0)))

    for x in product(func_list, repeat=1):
        final_numbers.add(x[0](0))
    
    # print(final_numbers)
    
    # print(len(final_numbers))
    
    return sum(final_numbers)

def gold_solution(lines: list[str]) -> int:
    func_list = parse_input(lines)
    
    final_numbers = set([0])
    final_set_length = len(final_numbers)
    
    while True:
        for func in func_list:
            for number in list(final_numbers):
                new_number = func(number)
                if len(str(new_number)) > 4:
                    new_number = number
                
                final_numbers.add(new_number)
        
        new_length = len(final_numbers)
        if new_length == final_set_length:
            break
    
        final_set_length = new_length
    
    return sum(final_numbers)
