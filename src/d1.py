from collections import Counter
from math import prod


def solution(input: str, least_common: bool = False) -> int:
    cnt = Counter(int(line) for line in input.splitlines())
    numbers = [n for n, _ in cnt.most_common()]
    filtered = numbers[:-4:-1] if least_common else numbers[:3]
    return prod(filtered)
    
