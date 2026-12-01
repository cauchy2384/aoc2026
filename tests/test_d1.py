from d1 import solution


def test_p1_example(lazy_datadir):
    input = (lazy_datadir/ "p1_example.txt").read_text()
    assert solution(input) == 186276

def test_p1_input(lazy_datadir):
    input = (lazy_datadir/ "p1_input.txt").read_text()
    assert solution(input) == 50516100

def test_p2_example(lazy_datadir):
    input = (lazy_datadir/ "p1_example.txt").read_text()
    assert solution(input, least_common=True) == 193050

def test_p2_input(lazy_datadir):
    input = (lazy_datadir/ "p1_input.txt").read_text()
    assert solution(input, least_common=True) == 65444400
