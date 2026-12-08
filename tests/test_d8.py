from d8 import solution


def test_p1_example():
    assert solution("abcde", 60, 8) == "dceacbed"


def test_p1_input():
    assert solution("hgvrmpqj", 1557, 16) == "gvhjrvqpmrhjqpmg"


def test_p2_example():
    assert solution("abcde", 60 + 100000000000000, 8) == "edebcaac"


def test_p2_input():
    assert solution("hgvrmpqj", 1557 + 100000000000000, 16) == "qvrmgjqpmgvhjqpr"
