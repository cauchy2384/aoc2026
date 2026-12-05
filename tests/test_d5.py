from d5 import solution


def test_p1_example(lazy_datadir):
    input = (lazy_datadir / "p1_example.txt").read_text()
    assert solution(input) == 4268


def test_p1_input(lazy_datadir):
    input = (lazy_datadir / "p1_input.txt").read_text()
    ans = solution(input)
    assert ans != 7591
    assert ans == 18827


def test_p2_example(lazy_datadir):
    input = (lazy_datadir / "p1_example.txt").read_text()
    assert solution(input, limit=None) == 35332647


def test_p2_input(lazy_datadir):
    input = (lazy_datadir / "p1_input.txt").read_text()
    assert solution(input, limit=None) == 40752998
