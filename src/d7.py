import re

from sympy import Eq, Symbol, parse_expr, solve


def solution(input: str, target: str = "SHOVEL") -> str:
    re_def = re.compile(r"(.+) is at (\d+),(\d+)")
    re_from = re.compile(r"(.+) is ([+-]\d+),([+-]\d+) from (.+)")
    re_between = re.compile(r"(.+) is between (.+) and (.+)")

    eqs = []
    for line in input.splitlines():
        match line:
            case match if match := re_def.search(line):
                (symbol, x, y) = (match.group(1), match.group(2), match.group(3))
                eqs.append((f"{symbol}_x", x))
                eqs.append((f"{symbol}_y", y))
            case match if match := re_from.search(line):
                (symbol, x, y, fr) = (
                    match.group(1),
                    match.group(2),
                    match.group(3),
                    match.group(4),
                )
                eqs.append((f"{fr}_x {x}", f"{symbol}_x"))
                eqs.append((f"{fr}_y {y}", f"{symbol}_y"))
            case match if match := re_between.search(line):
                (symbol, a, b) = (match.group(1), match.group(2), match.group(3))
                eqs.append((f"{symbol}_x", f"({a}_x + {b}_x)/2"))
                eqs.append((f"{symbol}_y", f"({a}_y + {b}_y)/2"))

    to_solve = []
    for eq in eqs:
        symeq = Eq(parse_expr(eq[0]), parse_expr(eq[1]))
        to_solve.append(symeq)

    sol = solve(to_solve)
    x = sol[Symbol(f"{target}_x")]
    y = sol[Symbol(f"{target}_y")]

    return f"{x},{y}"
