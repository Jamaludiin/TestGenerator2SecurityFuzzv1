```python
# test_calculator.py
from targets.Calculator import Calculator

def test_add_positive():
    calculator = Calculator()
    result = calculator.add(5, 3)
    assert result == 8
    assert isinstance(result, int)
    assert result == calculator.add(5, 3)

def test_add_edge_cases():
    calculator = Calculator()
    result = calculator.add(-5, 3)
    assert result == -2
    assert isinstance(result, int)
    result = calculator.add(5, -3)
    assert result == 2
    assert isinstance(result, int)
    result = calculator.add(0, 0)
    assert result == 0

def test_subtract_positive():
    calculator = Calculator()
    result = calculator.subtract(5, 3)
    assert result == 2
    assert isinstance(result, int)
    assert result == calculator.subtract(5, 3)

def test_subtract_edge_cases():
    calculator = Calculator()
    result = calculator.subtract(-5, 3)
    assert result == -8
    assert isinstance(result, int)
    result = calculator.subtract(5, -3)
    assert result == 8
    assert isinstance(result, int)
    result = calculator.subtract(0, 0)
    assert result == 0

def test_multiply_positive():
    calculator = Calculator()
    result = calculator.multiply(5, 3)
    assert result == 15
    assert isinstance(result, int)
    assert result == calculator.multiply(5, 3)

def test_multiply_edge_cases():
    calculator = Calculator()
    result = calculator.multiply(-5, 3)
    assert result == -15
    assert isinstance(result, int)
    result = calculator.multiply(5, -3)
    assert result == -15
    assert isinstance(result, int)
    result = calculator.multiply(0, 0)
    assert result == 0

def test_divide_positive():
    calculator = Calculator()
    result = calculator.divide(5, 3)
    assert result == 1.6666666666666667
    assert isinstance(result, float)
    assert result == calculator.divide(5, 3)

def test_divide_edge_cases():
    calculator = Calculator()
    result = calculator.divide(-5, 3)
    assert result == -1.6666666666666667
    assert isinstance(result, float)
    result = calculator.divide(5, -3)
    assert result == -1.6666666666666667
    assert isinstance(result, float)
    result = calculator.divide(0, 3)
    assert result == 0.0
    result = calculator.divide(5, 0)
    assert result == "Division by zero error"
```

Note that this test suite covers all methods of the Calculator class, including edge cases. It tests the methods with positive and negative numbers, zero and edge cases. Each test case includes assertions to ensure the expected result is returned.