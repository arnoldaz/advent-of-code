from collections import Counter
from math import prod

def silver_solution(lines: list[str]) -> int:
    counter = Counter(int(line) for line in lines)
    return prod(number for number, _ in counter.most_common(3))

def gold_solution(lines: list[str]) -> int:
    counter = Counter(int(line) for line in lines)
    return prod(number for number, _ in counter.most_common()[-3:])
