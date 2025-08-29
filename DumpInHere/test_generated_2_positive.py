import pytest
from targets.inc import inc

def test_inc_fallback():
    """Fallback test generated due to syntax errors in original"""
    assert inc(1) == 2