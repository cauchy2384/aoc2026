from d7 import solution


def test_p1_example(lazy_datadir):
    input = (lazy_datadir / "p1_example.txt").read_text()
    assert solution(input) == "10185,13797"


def test_p1_input(lazy_datadir):
    input = (lazy_datadir / "p1_input.txt").read_text()
    assert solution(input) == "10044,11358"


def test_p2_input(lazy_datadir):
    input = (lazy_datadir / "p1_input.txt").read_text()
    assert solution(input, target="X") == "10292,14807"
