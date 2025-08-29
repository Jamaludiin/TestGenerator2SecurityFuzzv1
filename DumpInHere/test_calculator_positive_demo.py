import pytest
from targets.{target_name} import {class_name}

def test_add_positive_numbers():
    """Test adding positive numbers"""
    calc = {class_name}()
    result = calc.add(5, 3)
    assert result == 8

def test_add_negative_numbers():
    """Test adding negative numbers"""
    calc = {class_name}()
    result = calc.add(-5, -3)
    assert result == -8

def test_add_mixed_numbers():
    """Test adding mixed positive and negative numbers"""
    calc = {class_name}()
    result = calc.add(10, -3)
    assert result == 7

def test_add_zero():
    """Test adding zero"""
    calc = {class_name}()
    result = calc.add(5, 0)
    assert result == 5

def test_subtract_positive_numbers():
    """Test subtracting positive numbers"""
    calc = {class_name}()
    result = calc.subtract(10, 3)
    assert result == 7

def test_subtract_negative_numbers():
    """Test subtracting negative numbers"""
    calc = {class_name}()
    result = calc.subtract(5, -3)
    assert result == 8

def test_multiply_positive_numbers():
    """Test multiplying positive numbers"""
    calc = {class_name}()
    result = calc.multiply(4, 5)
    assert result == 20

def test_multiply_by_zero():
    """Test multiplying by zero"""
    calc = {class_name}()
    result = calc.multiply(10, 0)
    assert result == 0

def test_divide_positive_numbers():
    """Test dividing positive numbers"""
    calc = {class_name}()
    result = calc.divide(10, 2)
    assert result == 5.0

def test_divide_negative_numbers():
    """Test dividing negative numbers"""
    calc = {class_name}()
    result = calc.divide(-10, -2)
    assert result == 5.0

