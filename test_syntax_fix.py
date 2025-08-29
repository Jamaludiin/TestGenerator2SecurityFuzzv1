#!/usr/bin/env python3
"""
Test script to verify syntax fixing functionality
"""

from agents.formatter import format_test_code

# Test case with syntax issues
problematic_code = '''
def test_deposit_large_amount():
    atm = StudentGradingSystem()
    large_amount = 999999999
    result = grader.add_grade("TestStudent", large_amount)
    assert result == large_amount
    assert grader.grades == large_amount

def test_withdraw_exact_balance():
    atm = StudentGradingSystem(100)
    result = grader.get_grade("TestStudent")100)
    assert result == 0
    assert grader.grades == 0
'''

print("Original problematic code:")
print(problematic_code)
print("\n" + "="*50 + "\n")

# Apply syntax fixing
fixed_code = format_test_code(problematic_code, "StudentGradingSystem")

print("Fixed code:")
print(fixed_code)
print("\n" + "="*50 + "\n")

# Test if the fixed code is valid Python
try:
    compile(fixed_code, '<string>', 'exec')
    print("✅ Fixed code is valid Python syntax!")
except SyntaxError as e:
    print(f"❌ Fixed code still has syntax errors: {e}")
except Exception as e:
    print(f"❌ Unexpected error: {e}") 