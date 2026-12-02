from collections import Counter


def distance(path: str, program: str) -> int:
    steps = 0
    for ch in program:
        steps += 1
        while path[steps % len(path)] != ch:
            steps += 1
    return steps


def rearrange(path: str, program: str) -> int:
    letters = Counter(program)
    position = 0
    ans = 0
    dist = len(path)

    while letters:
        if letters[path[position]]:
            ans += dist
            letters[path[position]] -= 1
            if letters[path[position]] == 0:
                del letters[path[position]]
            dist = len(path)
        else:
            dist -= 1
            position -= 1

    return ans
