from collections import deque


def solution(input: str, limit: int | None = 3) -> int:
    commands = [cmd.lstrip("[").rstrip("]") for cmd in input.rstrip("\n").split(" ")]

    combinations = set()
    q = deque([(0, 0)])

    while q:
        (val, level) = q.popleft()
        if val in combinations:
            continue
        if limit is not None and level > limit:
            continue

        combinations.add(val)

        for cmd in commands:
            next_val = execute(cmd, val)
            if next_val not in combinations:
                q.append((next_val, level + 1))

    return sum(combinations)


def execute(cmd: str, val: int) -> int:
    prev = val

    match cmd:
        case x if len(cmd) == 1:
            val = val * 10 + int(x)
        case x if cmd.startswith("*"):
            val *= int(x[1:])
        case x if cmd.startswith("/"):
            val //= int(x[1:])
        case "oct":
            val = int(str(oct(val))[2:])
        case "bksp":
            val //= 10
        case _:
            list = cmd.split("->")
            (a, b) = (str(list[0]), str(list[1]))
            val = int(str(val).replace(a, b))

    if len(str(val)) > 4:
        val = prev

    return val
