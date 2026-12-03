from d3 import rotated, solution


def test_p1_example(lazy_datadir):
    input = (lazy_datadir / "p1_example.txt").read_text()
    assert solution(input) == 5


def test_p1_input(lazy_datadir):
    input = (lazy_datadir / "p1_input.txt").read_text()
    assert solution(input) == 316


def test_p2_example(lazy_datadir):
    cases = [("p2_example1.txt", 6), ("p2_example2.txt", 5), ("p2_example3.txt", 196)]
    for f, expected in cases:
        input = (lazy_datadir / f).read_text()
        assert rotated(input) == expected


def test_p2_input(lazy_datadir):
    input = (lazy_datadir / "p1_input.txt").read_text()
    assert rotated(input) == 1273
