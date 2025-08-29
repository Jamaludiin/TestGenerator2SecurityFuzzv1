#!/usr/bin/env python3
"""
Test script to demonstrate improved indentation error checking and fixing
"""

import os
import sys
from pathlib import Path

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.formatter import format_test_code, _check_indentation_errors, _fix_common_indentation_errors, validate_test_structure

def test_indentation_error_detection():
    """Test the indentation error detection function"""
    print("🔍 Testing Indentation Error Detection")
    print("=" * 50)
    
    # Test cases with common indentation errors
    test_cases = [
        {
            "name": "Unindented code after for loop",
            "code": """
def test_performance():
    for i in range(1000):
    grader.add_grade(f"Student{i}", 80)
    assert len(grader.grades) == 1000
""",
            "expected_errors": 1
        },
        {
            "name": "Unindented code after if statement",
            "code": """
def test_condition():
    if condition:
    result = some_function()
    assert result == expected
""",
            "expected_errors": 1
        },
        {
            "name": "Inconsistent indentation",
            "code": """
def test_mixed_indentation():
    grader = Grader()
   grader.add_grade("Student", 85)  # 3 spaces instead of 4
    result = grader.get_grade("Student")
  assert result == 85  # 2 spaces instead of 4
""",
            "expected_errors": 2
        },
        {
            "name": "Correct indentation",
            "code": """
def test_correct():
    grader = Grader()
    grader.add_grade("Student", 85)
    result = grader.get_grade("Student")
    assert result == 85
""",
            "expected_errors": 0
        }
    ]
    
    for test_case in test_cases:
        print(f"\n📝 Testing: {test_case['name']}")
        issues = _check_indentation_errors(test_case['code'])
        print(f"   Found {len(issues)} indentation issues")
        if issues:
            for issue in issues:
                print(f"   ❌ {issue}")
        else:
            print("   ✅ No indentation issues found")
        
        # Test if the number of errors matches expected
        if len(issues) == test_case['expected_errors']:
            print("   ✅ Error count matches expected")
        else:
            print(f"   ❌ Expected {test_case['expected_errors']} errors, got {len(issues)}")

def test_indentation_error_fixing():
    """Test the indentation error fixing function"""
    print("\n🔧 Testing Indentation Error Fixing")
    print("=" * 50)
    
    # Test case with indentation errors
    broken_code = """
def test_performance():
    for i in range(1000):
    grader.add_grade(f"Student{i}", 80)
    assert len(grader.grades) == 1000
    if i > 500:
   result = grader.get_grade(f"Student{i}")
    assert result is not None
"""
    
    print("📝 Original code with indentation errors:")
    print(broken_code)
    
    print("\n🔍 Detected issues:")
    issues = _check_indentation_errors(broken_code)
    for issue in issues:
        print(f"   ❌ {issue}")
    
    print("\n🔧 Fixed code:")
    fixed_code = _fix_common_indentation_errors(broken_code)
    print(fixed_code)
    
    print("\n🔍 Checking fixed code:")
    remaining_issues = _check_indentation_errors(fixed_code)
    if remaining_issues:
        print("   ❌ Still has issues:")
        for issue in remaining_issues:
            print(f"      {issue}")
    else:
        print("   ✅ All indentation issues fixed!")

def test_formatter_with_indentation_errors():
    """Test the complete formatter with indentation errors"""
    print("\n🧪 Testing Complete Formatter with Indentation Errors")
    print("=" * 60)
    
    # Test case with multiple issues including indentation
    problematic_code = """
def test_grader_performance():
    grader = Grader()
for i in range(1000):
        grader.add_grade(f"Student{i}", 80)
        assert len(grader.grades) == 1000
    result = grader.get_grade("Student500")
    assert result == 80
"""
    
    print("📝 Original problematic code:")
    print(problematic_code)
    
    print("\n🔍 Validation before formatting:")
    validation_before = validate_test_structure(problematic_code)
    print(f"   Has function definition: {validation_before['has_function_definition']}")
    print(f"   Has assertion: {validation_before['has_assertion']}")
    print(f"   Has import: {validation_before['has_import']}")
    print(f"   Has indentation errors: {validation_before['has_indentation_errors']}")
    print(f"   Is valid syntax: {validation_before['is_valid_syntax']}")
    print(f"   Issues: {validation_before['issues']}")
    
    print("\n🔧 Formatting code...")
    formatted_code = format_test_code(problematic_code, "StudentGradingSystem")
    
    print("\n📝 Formatted code:")
    print(formatted_code)
    
    print("\n🔍 Validation after formatting:")
    validation_after = validate_test_structure(formatted_code)
    print(f"   Has function definition: {validation_after['has_function_definition']}")
    print(f"   Has assertion: {validation_after['has_assertion']}")
    print(f"   Has import: {validation_after['has_import']}")
    print(f"   Has indentation errors: {validation_after['has_indentation_errors']}")
    print(f"   Is valid syntax: {validation_after['is_valid_syntax']}")
    print(f"   Issues: {validation_after['issues']}")

def main():
    """Main test function"""
    print("🚀 Testing Improved Indentation Error Checking and Fixing")
    print("=" * 70)
    
    # Run all tests
    test_indentation_error_detection()
    test_indentation_error_fixing()
    test_formatter_with_indentation_errors()
    
    print("\n✅ All tests completed!")
    print("\n📋 Summary:")
    print("   - Added indentation error detection")
    print("   - Added automatic indentation fixing")
    print("   - Enhanced formatter with indentation checks")
    print("   - Updated validation to include indentation errors")
    print("   - Improved LLM prompts for indentation issues")

if __name__ == "__main__":
    main()

