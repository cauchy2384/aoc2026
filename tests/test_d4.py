from d4 import one, solution


def test_p1_example(lazy_datadir):
    input = (lazy_datadir / "p1_example.txt").read_text()
    assert solution(input) == 16


def test_p1_input(lazy_datadir):
    input = (lazy_datadir / "p1_input.txt").read_text()
    assert solution(input) == 8057


def test_p2_example(lazy_datadir):
    input = (lazy_datadir / "p2_example.txt").read_text()
    assert one(input) == 16


def test_p2_input(lazy_datadir):
    input = (lazy_datadir / "p1_input.txt").read_text()
    assert one(input) == 1921
