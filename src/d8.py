def solution(seed: str, start: int, size: int) -> str:
    total = len(seed)
    steps = 0
    while total < start + size:
        steps += 1
        total += steps

    def unwrap(idx: int) -> str:
        sz = total
        for s in reversed(range(1, steps + 1)):
            sz -= s
            if idx >= sz:
                # 2:
                # abcdea cb
                # 012345 67
                #        01
                # sz = 6
                # s = 2
                # 1 -> 7
                # 2 -> 6
                # b 7 = 5 + 2 - (1 - 1)
                # c 6 = 5 + 2 - (2 - 1)
                #
                # 3:
                # ab c d e acb e d c
                # 01 2 3 4 567 8 9 10
                #
                # 4 -> 8  = 8 - 1 + 3 - (4 - (3 - 1)) = 7 + 3 - 2 = 7 + 1
                # 3 -> 9  = 8 - 1 + 3 - (3 - (3 - 1)) = 7 + 3 - 1 = 7 + 2
                # 2 -> 10 = 8 - 1 + 3 - (2 - (3 - 1)) = 7 + 3 - 0 = 7 + 3
                #
                # idx = (sz - 1) + step - (prev - (step - 1)
                # idx = sz - 1 + step - (prev - step + 1)
                # idx = sz - 1 + step - prev + step - 1
                # idx = sz + 2 * step - prev - 2
                # prev = sz + 2 * step - idx - 2
                idx = sz + 2 * s - idx - 2

        return seed[idx]

    ans = []
    for i in range(size):
        ans.append(unwrap(start - 1 + i))

    return "".join(ans)
