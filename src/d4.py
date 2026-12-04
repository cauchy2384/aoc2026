from textwrap import wrap


def solution(input: str) -> int:
    lines = [line.rstrip("\n") for line in input.splitlines()]

    total = 0
    for line in lines:
        # print(line, smart(line))
        total += smart(line)

    return total


def one(input: str) -> int:
    # print(input)
    line = input.replace("\n", "")
    # print(line)
    return smart(line)


def smart(line: str) -> int:
    print(line)
    for i in range(1, len(line) + 1):
        print(i)
        if evaluate(line, i):
            return i
    return -1


def evaluate(line: str, n: int) -> bool:
    for j in reversed(range(1, n + 1)):
        pattern = list("?" * n)
        ss = ["?" * (n - j) + line[:j]]
        ss.extend(wrap(line[j:], width=n))

        def fits(pattern=pattern, ss=ss) -> bool:
            for s in ss:
                for i, c in enumerate(s):
                    if c == "?":
                        continue
                    elif pattern[i] == "?":
                        pattern[i] = c
                    elif pattern[i] != c:
                        return False
            return True

        if fits():
            return True

    return False


def brute(line: str) -> int:
    colors = "roygbv"

    opts = [""]
    for c in line:
        if c != "?":
            opts = [opt + c for opt in opts]
        else:
            vars = []
            for color in colors:
                vars.extend([opt + color for opt in opts])
            opts = vars

        for pattern in opts:
            if cmp(build(pattern, len(line)), line):
                return len(pattern)

    return 0


def build(pattern: str, n: int) -> str:
    s = ""
    while len(s) < n:
        s += pattern

    return s[:n]


def cmp(a, b: str) -> bool:
    if len(a) != len(b):
        return False

    for i in range(len(a)):
        if a[i] == "?" or b[i] == "?":
            continue
        if a[i] != b[i]:
            return False

    return True
