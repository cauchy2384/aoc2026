from textwrap import wrap


def solution(input: str) -> int:
    lines = [line.rstrip("\n") for line in input.splitlines()]

    total = 0
    for line in lines:
        total += smart(line)

    return total


def one(input: str) -> int:
    line = input.replace("\n", "")
    return smart(line)


def smart(line: str) -> int:
    for i in range(1, len(line) + 1):
        if evaluate(line, i):
            return i
    return -1


def evaluate(line: str, n: int) -> bool:
    pattern = list("?" * n)
    ss = wrap(line, width=n)

    for s in ss:
        for i, c in enumerate(s):
            if c == "?":
                continue
            elif pattern[i] == "?":
                pattern[i] = c
            elif pattern[i] != c:
                return False
    return True
