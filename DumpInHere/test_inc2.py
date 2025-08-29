# this inside the tests folder

# test_inc.py
# Where tests are written

from targets.inc import inc
# this should get the testinputs from generate_input_value2

# test_inc.py
import pytest



from targets.inc import inc
from agents.generate_input_valueReal import get_pass_input, get_fail_input, get_security_input

def test_positive_case():
    input_value = get_pass_input()
    assert inc(input_value) == input_value + 1

def test_negative_case():
    input_value = get_fail_input()
    assert inc(input_value) != input_value + 1

def test_security_case():
    input_value = get_security_input()
    try:
        result = inc(input_value)
        # Optionally assert that the result is NOT code execution
        assert not isinstance(result, str) or "<script>" not in result
    except Exception as e:
        assert "danger" not in str(e)  # You can customize what behavior you consider a fail
