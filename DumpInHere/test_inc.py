# test_inc.py
# Where tests are written

from targets.inc import inc


def test_inc_positive_case1():
    assert inc(4) == 5

def test_inc_positive_case2():
    assert inc(10) == 11


def test_inc_none_input_fails():
    assert inc(None) == 2




def test_inc_negative_string_input():
    assert inc("string") == "string1"
