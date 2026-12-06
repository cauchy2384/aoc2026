from d6 import solution, unwrap


def test_p1_example(lazy_datadir):
    input = (lazy_datadir / "p1_example.txt").read_text()
    assert solution(input) == 6


def test_p1_input(lazy_datadir):
    input = (lazy_datadir / "p1_input.txt").read_text()
    assert solution(input) == 1024


def test_p2_example(lazy_datadir):
    input = (lazy_datadir / "p1_example.txt").read_text()
    assert unwrap(input, "7", {"1": (11, 20), "2": (10, 22), "3": (12, 20)}) == "12,22"


def test_p2_input(lazy_datadir):
    input = (lazy_datadir / "p1_input.txt").read_text()
    assert (
        unwrap(input, "2026", {"1": (47, 30), "2": (29, 59), "3": (56, 35)}) == "34,52"
    )
