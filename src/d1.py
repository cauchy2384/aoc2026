from collections import Counter
from functools import reduce


def solution(input: str, least_common: bool = False) -> int:
    cnt = Counter(int(line) for line in input.splitlines())
    numbers = [t[0] for t in cnt.most_common()]
    filtered = numbers[:-4:-1] if least_common else numbers[:3]
    print(filtered)
    return reduce(lambda a, b: a * b, filtered)
    
