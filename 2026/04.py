# pylint: disable-all

from collections import Counter
import math
from textwrap import wrap

from utils.grid import Grid

def parse_input(lines: list[str]) -> None:
    pass


def find_repeated_len(barcode: str) -> int:
    for i in range(len(barcode)):
        start = barcode[:i+1]
        repeat = math.ceil(len(barcode) / len(start))

        repeated_start = start * repeat
        if repeated_start.startswith(barcode):
            return i + 1

    return -1

def recursive_shit(barcode: str) -> int:
    if "?" not in barcode:
        return find_repeated_len(barcode)

    index = barcode.find("?")

    min_len = 9999999999
    for color in ("r", "o", "y", "g", "b", "v"):
        new_barcode = barcode[:index] + color + barcode[index+1:]
        min_len = min(min_len, recursive_shit(new_barcode))

    return min_len

def silver_solution(lines: list[str]) -> int:

    answer = 0
    for line in lines:
        answer += calc(line)

    return answer

    for i, x in enumerate(lines):
        answer += recursive_shit(x)
        print(i)
    
   
    return answer

def chunkstring(string: str, length: int):
    return [string[0+i:length+i] for i in range(0, len(string), length)]

def calc(test: str) -> int:
    for i in range(1, len(test) + 1):
    # for i in range(16, 17):
        # print(i)
        x = chunkstring(test, i)
        # x = wrap(test, width=i)
        grid = Grid(x)
        
        columns = grid.get_columns("?")

        is_good = True
        for column in columns:
            y = set(column) - set("?")
            if len(y) > 1:
                is_good = False
                break

        # grid.print(2)
        # print("==============")

        if is_good:
            return i

    return -1

def gold_solution(lines: list[str]) -> int:
    # test = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
    # test = "o??v???y"
    test = "".join(lines)

    return calc(test)