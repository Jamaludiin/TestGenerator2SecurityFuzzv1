import pytest
from targets.Calculator import Calculator

def test_calculator_security():
    calc = Calculator()
    
    # Test type coercion vulnerabilities
    with pytest.raises(TypeError):
        calc.add("string", 5)
    with pytest.raises(TypeError):
        calc.subtract(5, "string")
    with pytest.raises(TypeError):
        calc.multiply("string", 5)
    with pytest.raises(TypeError):
        calc.divide("string", 5)
    
    # Test division by zero protection
    assert calc.divide(10, 0) == "Division by zero error"
    
    # Test overflow protection
    large_num = 2**63
    assert calc.add(large_num, large_num) == 2 * large_num

def test_calculator_input_sanitization():
    calc = Calculator()
    
    # Test with various malicious inputs
    malicious_inputs = [None, [], {}, "", "NaN", "Infinity"]
    
    for input_val in malicious_inputs:
        with pytest.raises(TypeError):
            calc.add(input_val, 5)
        with pytest.raises(TypeError):
            calc.subtract(5, input_val)
        with pytest.raises(TypeError):
            calc.multiply(input_val, 5)
        with pytest.raises(TypeError):
            calc.divide(input_val, 5)
