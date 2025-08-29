import pytest
from targets.inc import inc

def test_inc_positive():
    assert inc(4) == 5

def test_inc_negative():
    assert inc(-1) == 0

def test_inc_edge_case():
    assert inc(0) == 1

def test_inc_error():
    with pytest.raises(TypeError):
        inc("invalid")