from d2 import distance, rearrange


def test_p1_example(lazy_datadir):
    cases = [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35)
    ]
    for program, result in cases:
        assert distance("roygbv", program) == result


def test_p1_input(lazy_datadir):
    program = (lazy_datadir/ "p1_input.txt").read_text().rstrip('\n')

    assert distance("roygbv", program) == 3672


def test_p2_example(lazy_datadir):
    cases = [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103)
    ]
    for program, result in cases:
        assert rearrange("roygbv", program) == result

def test_p2_input(lazy_datadir):
    program = (lazy_datadir/ "p1_input.txt").read_text().rstrip('\n')

    assert rearrange("roygbv", program) == 5959

