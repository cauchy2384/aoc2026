from d6 import solution


def test_p1_example(lazy_datadir):
    input = (lazy_datadir / "p1_example.txt").read_text()
    assert solution(input) == 0


def test_p1_input(lazy_datadir):
    input = (lazy_datadir / "p1_input.txt").read_text()
    assert solution(input) == 0
