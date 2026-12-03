def solution(input: str) -> int:
    lines = input.splitlines()

    trees = set()
    rows = []
    for r, line in enumerate(lines):
        row = []
        for c, s in enumerate(line):
            if s == "#":
                trees.add((r, c))
                row.append((r, c))
        if row:
            rows.append(row)

    squares = 0
    for row in rows:
        for i, tree in enumerate(row):
            for j in range(i + 1, len(row)):
                next = row[j]
                delta = next[1] - tree[1]
                if (tree[0] + delta, tree[1]) in trees and (
                    next[0] + delta,
                    next[1],
                ) in trees:
                    squares += 1

    return squares


def rotated(input: str) -> int:
    lines = input.splitlines()

    trees = set()
    row = []
    for r, line in enumerate(lines):
        for c, s in enumerate(line):
            if s == "#":
                trees.add((r, c))
                row.append((r, c))

    squares = set()
    for i, A in enumerate(row):
        for j in range(i + 1, len(row)):
            B = row[j]
            delta_row = B[0] - A[0]
            delta_col = B[1] - A[1]
            C = (A[0] + delta_col, A[1] - delta_row)
            D = (B[0] + delta_col, B[1] - delta_row)
            if C in trees and D in trees:
                squares.add(tuple(sorted([A, B, C, D])))

    return len(squares)
