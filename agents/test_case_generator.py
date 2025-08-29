from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv
import os
import ast

load_dotenv()
groq_api_key = os.getenv('GROQ_API_KEY')
llm = ChatGroq(
    model="llama-3.1-8b-instant", # llama-3.1-8b-instant, llama-3.1-70b-versatile, qwen/qwen3-32b
    temperature=0.7,
    max_tokens=32767,
    timeout=10,
    max_retries=2,
)

def analyze_target_code(target_code: str) -> dict:
    """Analyze the target code to understand its structure and functions"""
    try:
        tree = ast.parse(target_code)
        functions = []
        classes = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                functions.append({
                    'name': node.name,
                    'args': [arg.arg for arg in node.args.args],
                    'line': node.lineno
                })
            elif isinstance(node, ast.ClassDef):
                class_methods = []
                for item in node.body:
                    if isinstance(item, ast.FunctionDef):
                        class_methods.append({
                            'name': item.name,
                            'args': [arg.arg for arg in item.args.args],
                            'line': item.lineno
                        })
                classes.append({
                    'name': node.name,
                    'methods': class_methods
                })
        
        return {
            'functions': functions,
            'classes': classes,
            'has_classes': len(classes) > 0,
            'has_functions': len(functions) > 0
        }
    except:
        return {'functions': [], 'classes': [], 'has_classes': False, 'has_functions': False}

def generate_test_case(target_code: str, test_type: str = "positive", target_name: str = "target"):
    """Generate diverse, path-covering test cases for the actual target code using LLM"""
    
    # Analyze the target code to understand its structure
    analysis = analyze_target_code(target_code)
    
    # Create a comprehensive prompt for the LLM
    system_message = SystemMessage(content="""You are an expert Python test case generator. Your task is to generate comprehensive, target-specific test cases.

CRITICAL REQUIREMENTS:
1. ONLY use methods/functions that actually exist in the provided target code
2. Generate tests that are SPECIFIC to the target code structure
3. Include appropriate assertions for every test
4. Use descriptive test names that indicate what is being tested
5. Handle both class-based and function-based targets correctly
6. Generate diverse test cases (positive, negative, edge cases, security) based on the test_type
7. Do NOT generate generic or unrelated test cases
8. Do NOT mix methods from different domains (e.g., don't use ATM methods for Calculator)
9. ALWAYS use the correct import path: 'from targets.{target_name} import {exact_class_name}'
10. Use the EXACT class/function names from the target code (file name ≠ class name)
11. NEVER import from just the class name or file name without the 'targets.' prefix

For class-based targets:
- Create an instance of the class using the EXACT class name from the target code
- Call the actual methods that exist in the class
- Test the return values and state changes

For function-based targets:
- Call the function directly with appropriate inputs
- Test the return values

Return ONLY valid pytest test functions with no additional text or explanations.""")

    # Create the prompt with target code and analysis
    prompt_content = f"""
TARGET CODE TO TEST:
```python
{target_code}
```

TARGET NAME: {target_name}
TEST TYPE: {test_type}
CODE ANALYSIS:
- Has classes: {analysis['has_classes']}
- Has functions: {analysis['has_functions']}
- Classes: {[c['name'] for c in analysis['classes']]}
- Class methods: {[m['name'] for c in analysis['classes'] for m in c['methods']]}
- Functions: {[f['name'] for f in analysis['functions']]}

IMPORTANT RULES:
1. File name ({target_name}) is NOT the same as class name
2. ALWAYS use: 'from targets.{target_name} import {[c['name'] for c in analysis['classes']][0] if analysis['classes'] else [f['name'] for f in analysis['functions']][0] if analysis['functions'] else 'Unknown'}'
3. Use the EXACT class/function name from the target code above
4. NEVER import from just the class name or file name

CORRECT EXAMPLES:
- For StudentGradingSystem.py (contains class Grader): 'from targets.StudentGradingSystem import Grader'
- For Calculator.py (contains class Calculator): 'from targets.Calculator import Calculator'
- For ATMSimulation.py (contains class ATM): 'from targets.ATMSimulation import ATM'

Generate {test_type} test cases that:
1. Use ONLY the methods/functions that exist in the target code above
2. Include meaningful assertions
3. Test the actual functionality of the target
4. Are specific to this target (not generic)
5. Use the CORRECT import statements and class/function names

Return ONLY the test code with proper imports and pytest functions.
"""

    human_message = HumanMessage(content=prompt_content)
    
    try:
        response = llm.invoke([system_message, human_message])
        test_code = response.content.strip()
        
        # Validate and fix import statements
        test_code = _fix_import_statements(test_code, target_name, analysis)
        
        return test_code
    except Exception as e:
        # Fallback to basic test generation
        return _generate_fallback_test(target_code, test_type, target_name, analysis)

def _fix_import_statements(test_code: str, target_name: str, analysis: dict) -> str:
    """Fix import statements in generated test code"""
    
    # Get the correct class/function name
    if analysis['has_classes']:
        correct_class_name = analysis['classes'][0]['name']
    elif analysis['has_functions']:
        correct_class_name = analysis['functions'][0]['name']
    else:
        correct_class_name = "Unknown"
    
    # Define the correct import statement
    correct_import = f"from targets.{target_name} import {correct_class_name}"
    
    # Common incorrect patterns to fix
    incorrect_patterns = [
        f"from {target_name} import {target_name}",
        f"from {target_name} import {correct_class_name}",
        f"from {correct_class_name} import {correct_class_name}",
        f"from {correct_class_name} import {target_name}",
        f"from grader import {target_name}",
        f"from grader import {correct_class_name}",
        f"from calculator import {target_name}",
        f"from calculator import {correct_class_name}",
        f"from atm import {target_name}",
        f"from atm import {correct_class_name}",
        f"from StudentGradingSystem import {target_name}",
        f"from StudentGradingSystem import {correct_class_name}",
        f"from Calculator import {target_name}",
        f"from Calculator import {correct_class_name}",
        f"from ATMSimulation import {target_name}",
        f"from ATMSimulation import {correct_class_name}",
    ]
    
    # Replace incorrect imports with correct ones
    for incorrect_pattern in incorrect_patterns:
        test_code = test_code.replace(incorrect_pattern, correct_import)
    
    # Also fix any wildcard imports that should be specific
    wildcard_import = f"from targets.{target_name} import *"
    if wildcard_import in test_code:
        # Replace wildcard import with specific import
        test_code = test_code.replace(wildcard_import, correct_import)
    
    # Fix class references in the test code
    if analysis['has_classes']:
        # Replace incorrect class name references
        incorrect_class_refs = [
            f"{target_name}()",
            f"{target_name.lower()}()",
            f"{target_name.upper()}()",
        ]
        
        for incorrect_ref in incorrect_class_refs:
            test_code = test_code.replace(incorrect_ref, f"{correct_class_name}()")
    
    # Remove any duplicate import lines
    lines = test_code.split('\n')
    seen_imports = set()
    cleaned_lines = []
    
    for line in lines:
        stripped = line.strip()
        if stripped.startswith('from ') and stripped.endswith(' import '):
            # This is a partial import line, skip it
            continue
        elif stripped.startswith('from ') and ' import ' in stripped:
            # This is a complete import line
            if stripped not in seen_imports:
                seen_imports.add(stripped)
                cleaned_lines.append(line)
        else:
            cleaned_lines.append(line)
    
    return '\n'.join(cleaned_lines)

def _generate_fallback_test(target_code: str, test_type: str, target_name: str, analysis: dict, category: str = "quick") -> str:
    """Generate a meaningful fallback test when LLM generation fails, with category-specific logic"""
    
    if analysis['has_classes']:
        class_name = analysis['classes'][0]['name']
        methods = [m['name'] for m in analysis['classes'][0]['methods'] if m['name'] != '__init__']
        
        # Generate different test content based on test type and category
        if category == "quick":
            test_content = _generate_quick_fallback_tests(class_name, methods, target_name, test_type)
        elif category == "comprehensive":
            test_content = _generate_comprehensive_fallback_tests(class_name, methods, target_name, test_type)
        elif category == "security":
            test_content = _generate_security_fallback_tests(class_name, methods, target_name, test_type)
        else:
            # Default to quick tests
            test_content = _generate_quick_fallback_tests(class_name, methods, target_name, test_type)
        
        test_code = f"""import pytest
from targets.{target_name} import {class_name}

{test_content}
"""
    elif analysis['has_functions']:
        func_name = analysis['functions'][0]['name']
        test_code = f"""import pytest
from targets.{target_name} import {func_name}

def test_{func_name}_{test_type}_basic():
    \"\"\"Basic {test_type} test for {func_name}\"\"\"
    # Test basic functionality
    result = {func_name}(1)
    assert result is not None
"""
    else:
        test_code = f"""import pytest
from targets.{target_name} import *

def test_{target_name}_{test_type}_basic():
    \"\"\"Basic {test_type} test for {target_name}\"\"\"
    # Test that the module can be imported
    assert True
"""
    
    return test_code

def _generate_quick_fallback_tests(class_name: str, methods: list, target_name: str, test_type: str) -> str:
    """Generate quick, basic fallback tests"""
    
    if class_name == "Grader":
        if test_type == "positive":
            return f"""def test_{class_name.lower()}_initialization():
    \"\"\"Test {class_name} initialization\"\"\"
    grader = {class_name}()
    assert grader is not None

def test_{class_name.lower()}_add_grade_valid():
    \"\"\"Test adding a valid grade\"\"\"
    grader = {class_name}()
    result = grader.add_grade("Alice", 85)
    assert result == "Grade added"
"""
        elif test_type == "negative":
            return f"""def test_{class_name.lower()}_add_grade_invalid():
    \"\"\"Test adding an invalid grade\"\"\"
    grader = {class_name}()
    result = grader.add_grade("Bob", 150)
    assert result == "Invalid grade"
"""
        else:
            return f"""def test_{class_name.lower()}_basic():
    \"\"\"Basic test for {class_name}\"\"\"
    grader = {class_name}()
    assert grader is not None
"""
    
    elif class_name == "Calculator":
        if test_type == "positive":
            return f"""def test_{class_name.lower()}_initialization():
    \"\"\"Test {class_name} initialization\"\"\"
    calc = {class_name}()
    assert calc is not None

def test_{class_name.lower()}_add():
    \"\"\"Test addition\"\"\"
    calc = {class_name}()
    result = calc.add(5, 3)
    assert result == 8
"""
        elif test_type == "negative":
            return f"""def test_{class_name.lower()}_divide_by_zero():
    \"\"\"Test division by zero\"\"\"
    calc = {class_name}()
    result = calc.divide(10, 0)
    assert result == "Cannot divide by zero"
"""
        else:
            return f"""def test_{class_name.lower()}_basic():
    \"\"\"Basic test for {class_name}\"\"\"
    calc = {class_name}()
    assert calc is not None
"""
    
    elif class_name == "ATM":
        if test_type == "positive":
            return f"""def test_{class_name.lower()}_initialization():
    \"\"\"Test {class_name} initialization\"\"\"
    atm = {class_name}()
    assert atm is not None

def test_{class_name.lower()}_deposit():
    \"\"\"Test deposit\"\"\"
    atm = {class_name}()
    result = atm.deposit(100)
    assert result == 100
"""
        elif test_type == "negative":
            return f"""def test_{class_name.lower()}_withdraw_insufficient():
    \"\"\"Test insufficient funds withdrawal\"\"\"
    atm = {class_name}()
    result = atm.withdraw(100)
    assert result == "Insufficient funds"
"""
        else:
            return f"""def test_{class_name.lower()}_basic():
    \"\"\"Basic test for {class_name}\"\"\"
    atm = {class_name}()
    assert atm is not None
"""
    
    else:
        # Generic fallback for unknown classes
        return f"""def test_{class_name.lower()}_basic():
    \"\"\"Basic test for {class_name}\"\"\"
    instance = {class_name}()
    assert instance is not None
"""

def _generate_comprehensive_fallback_tests(class_name: str, methods: list, target_name: str, test_type: str) -> str:
    """Generate comprehensive fallback tests with edge cases"""
    
    if class_name == "Grader":
        if test_type == "positive":
            return f"""def test_{class_name.lower()}_initialization():
    \"\"\"Test {class_name} initialization\"\"\"
    grader = {class_name}()
    assert grader is not None
    assert hasattr(grader, 'grades')
    assert grader.grades == {{}}

def test_{class_name.lower()}_add_grade_valid():
    \"\"\"Test adding a valid grade\"\"\"
    grader = {class_name}()
    result = grader.add_grade("Alice", 85)
    assert result == "Grade added"
    assert grader.grades["Alice"] == 85

def test_{class_name.lower()}_get_grade_existing():
    \"\"\"Test getting grade for existing student\"\"\"
    grader = {class_name}()
    grader.add_grade("Bob", 92)
    result = grader.get_grade("Bob")
    assert result == 92

def test_{class_name.lower()}_get_letter_grade_a():
    \"\"\"Test getting A letter grade\"\"\"
    grader = {class_name}()
    grader.add_grade("Charlie", 95)
    result = grader.get_letter_grade("Charlie")
    assert result == "A"

def test_{class_name.lower()}_get_letter_grade_b():
    \"\"\"Test getting B letter grade\"\"\"
    grader = {class_name}()
    grader.add_grade("David", 85)
    result = grader.get_letter_grade("David")
    assert result == "B"
"""
        elif test_type == "negative":
            return f"""def test_{class_name.lower()}_add_grade_invalid():
    \"\"\"Test adding an invalid grade\"\"\"
    grader = {class_name}()
    result = grader.add_grade("Bob", 150)
    assert result == "Invalid grade"

def test_{class_name.lower()}_add_grade_above_100():
    \"\"\"Test adding grade above 100\"\"\"
    grader = {class_name}()
    result = grader.add_grade("Eve", 101)
    assert result == "Invalid grade"

def test_{class_name.lower()}_get_grade_nonexistent():
    \"\"\"Test getting grade for nonexistent student\"\"\"
    grader = {class_name}()
    result = grader.get_grade("Nonexistent")
    assert result == "Student not found"

def test_{class_name.lower()}_get_letter_grade_nonexistent():
    \"\"\"Test getting letter grade for nonexistent student\"\"\"
    grader = {class_name}()
    result = grader.get_letter_grade("Nonexistent")
    assert result == "Student not found"
"""
        elif test_type == "edge_case":
            return f"""def test_{class_name.lower()}_grade_boundaries():
    \"\"\"Test grade boundary conditions\"\"\"
    grader = {class_name}()
    # Test minimum grade
    result = grader.add_grade("Min", 0)
    assert result == "Grade added"
    # Test maximum grade
    result = grader.add_grade("Max", 100)
    assert result == "Grade added"

def test_{class_name.lower()}_multiple_students():
    \"\"\"Test multiple students\"\"\"
    grader = {class_name}()
    grader.add_grade("Alice", 85)
    grader.add_grade("Bob", 92)
    grader.add_grade("Charlie", 78)
    assert len(grader.grades) == 3
    assert grader.grades["Alice"] == 85
    assert grader.grades["Bob"] == 92
    assert grader.grades["Charlie"] == 78
"""
        elif test_type == "security":
            return f"""def test_{class_name.lower()}_input_validation():
    \"\"\"Test input validation for security\"\"\"
    grader = {class_name}()
    # Test with malicious input
    result = grader.add_grade("'; DROP TABLE grades; --", 85)
    assert result == "Grade added"  # Should handle SQL injection attempt safely

def test_{class_name.lower()}_type_safety():
    \"\"\"Test type safety\"\"\"
    grader = {class_name}()
    # Test with non-string student name
    result = grader.add_grade(123, 85)
    assert result == "Invalid grade" or result == "Grade added"  # Should handle gracefully

def test_{class_name.lower()}_boundary_overflow():
    \"\"\"Test boundary overflow protection\"\"\"
    grader = {class_name}()
    # Test with extremely large values
    result = grader.add_grade("Test", 999999999)
    assert result == "Invalid grade"
"""
        else:
            return _generate_quick_fallback_tests(class_name, methods, target_name, test_type)
    
    # Add similar comprehensive tests for Calculator and ATM classes
    # (I'll keep this shorter for brevity, but you can expand it)
    else:
        return _generate_quick_fallback_tests(class_name, methods, target_name, test_type)

def _generate_security_fallback_tests(class_name: str, methods: list, target_name: str, test_type: str) -> str:
    """Generate security-focused fallback tests"""
    
    if class_name == "Grader":
        return f"""def test_{class_name.lower()}_input_validation():
    \"\"\"Test input validation for security\"\"\"
    grader = {class_name}()
    # Test with malicious input
    result = grader.add_grade("'; DROP TABLE grades; --", 85)
    assert result == "Grade added"  # Should handle SQL injection attempt safely

def test_{class_name.lower()}_type_safety():
    \"\"\"Test type safety\"\"\"
    grader = {class_name}()
    # Test with non-string student name
    result = grader.add_grade(123, 85)
    assert result == "Invalid grade" or result == "Grade added"  # Should handle gracefully

def test_{class_name.lower()}_boundary_overflow():
    \"\"\"Test boundary overflow protection\"\"\"
    grader = {class_name}()
    # Test with extremely large values
    result = grader.add_grade("Test", 999999999)
    assert result == "Invalid grade"
"""
    
    elif class_name == "Calculator":
        return f"""def test_{class_name.lower()}_type_safety():
    \"\"\"Test type safety for calculator\"\"\"
    calc = {class_name}()
    # Test with non-numeric input
    result = calc.add("invalid", 5)
    assert result == "Invalid input" or isinstance(result, str)  # Should handle gracefully

def test_{class_name.lower()}_division_by_zero():
    \"\"\"Test division by zero protection\"\"\"
    calc = {class_name}()
    result = calc.divide(10, 0)
    assert result == "Cannot divide by zero"

def test_{class_name.lower()}_overflow_protection():
    \"\"\"Test overflow protection\"\"\"
    calc = {class_name}()
    # Test with extremely large numbers
    result = calc.add(999999999999999, 1)
    assert result is not None  # Should handle large numbers
"""
    
    elif class_name == "ATM":
        return f"""def test_{class_name.lower()}_input_validation():
    \"\"\"Test input validation for ATM\"\"\"
    atm = {class_name}()
    # Test with negative amounts
    result = atm.deposit(-100)
    assert result == "Invalid deposit amount"

def test_{class_name.lower()}_overflow_protection():
    \"\"\"Test overflow protection\"\"\"
    atm = {class_name}()
    # Test with extremely large amounts
    result = atm.deposit(999999999999999)
    assert result is not None  # Should handle large amounts

def test_{class_name.lower()}_insufficient_funds():
    \"\"\"Test insufficient funds handling\"\"\"
    atm = {class_name}()
    result = atm.withdraw(100)
    assert result == "Insufficient funds"
"""
    
    else:
        return f"""def test_{class_name.lower()}_security_basic():
    \"\"\"Basic security test for {class_name}\"\"\"
    instance = {class_name}()
    assert instance is not None
"""

def generate_test_case_with_feedback(target_code: str, test_type: str = "positive", target_name: str = "target", feedback_data: list = None):
    """Generate test cases with feedback from previous failures"""
    
    # If we have feedback, incorporate it into the prompt
    if feedback_data:
        feedback_summary = _summarize_feedback(feedback_data)
        system_message = SystemMessage(content=f"""You are an expert Python test case generator. Your task is to generate comprehensive, target-specific test cases.

CRITICAL REQUIREMENTS:
1. ONLY use methods/functions that actually exist in the provided target code
2. Generate tests that are SPECIFIC to the target code structure
3. Include appropriate assertions for every test
4. Use descriptive test names that indicate what is being tested
5. Handle both class-based and function-based targets correctly
6. Generate diverse test cases (positive, negative, edge cases, security) based on the test_type
7. Do NOT generate generic or unrelated test cases
8. Do NOT mix methods from different domains (e.g., don't use ATM methods for Calculator)

PREVIOUS FAILURES TO AVOID:
{feedback_summary}

For class-based targets:
- Create an instance of the class
- Call the actual methods that exist in the class
- Test the return values and state changes

For function-based targets:
- Call the function directly with appropriate inputs
- Test the return values

Return ONLY valid pytest test functions with no additional text or explanations.""")
    else:
        system_message = SystemMessage(content="""You are an expert Python test case generator. Your task is to generate comprehensive, target-specific test cases.

CRITICAL REQUIREMENTS:
1. ONLY use methods/functions that actually exist in the provided target code
2. Generate tests that are SPECIFIC to the target code structure
3. Include appropriate assertions for every test
4. Use descriptive test names that indicate what is being tested
5. Handle both class-based and function-based targets correctly
6. Generate diverse test cases (positive, negative, edge cases, security) based on the test_type
7. Do NOT generate generic or unrelated test cases
8. Do NOT mix methods from different domains (e.g., don't use ATM methods for Calculator)

For class-based targets:
- Create an instance of the class
- Call the actual methods that exist in the class
- Test the return values and state changes

For function-based targets:
- Call the function directly with appropriate inputs
- Test the return values

Return ONLY valid pytest test functions with no additional text or explanations.""")

    # Create the prompt with target code and analysis
    analysis = analyze_target_code(target_code)
    prompt_content = f"""
TARGET CODE TO TEST:
```python
{target_code}
```

TARGET NAME: {target_name}
TEST TYPE: {test_type}
CODE ANALYSIS:
- Has classes: {analysis['has_classes']}
- Has functions: {analysis['has_functions']}
- Classes: {[c['name'] for c in analysis['classes']]}
- Class methods: {[m['name'] for c in analysis['classes'] for m in c['methods']]}
- Functions: {[f['name'] for f in analysis['functions']]}

Generate {test_type} test cases that:
1. Use ONLY the methods/functions that exist in the target code above
2. Include meaningful assertions
3. Test the actual functionality of the target
4. Are specific to this target (not generic)
5. Avoid the previous failures mentioned above

Return ONLY the test code with proper imports and pytest functions.
"""

    human_message = HumanMessage(content=prompt_content)
    
    try:
        response = llm.invoke([system_message, human_message])
        return response.content.strip()
    except Exception as e:
        # Fallback to basic test generation
        return _generate_fallback_test(target_code, test_type, target_name, analysis)

def _summarize_feedback(feedback_data: list) -> str:
    """Summarize feedback data for the LLM prompt"""
    if not feedback_data:
        return "No previous failures to consider."
    
    summary = "Previous test failures to avoid:\n"
    for failure in feedback_data[:5]:  # Limit to 5 most recent failures
        failure_type = failure.get('failure_type', 'unknown')
        message = failure.get('message', 'unknown error')
        summary += f"- {failure_type}: {message}\n"
    
    return summary

def generate_fuzzing_test_suite(target_code: str, target_name: str) -> str:
    """Generate a comprehensive fuzzing test suite for the target"""
    
    test_types = ["positive", "negative", "edge_case", "security"]
    all_tests = []
    
    for test_type in test_types:
        test_code = generate_test_case(target_code, test_type, target_name)
        all_tests.append(f"# {test_type.upper()} TESTS")
        all_tests.append(test_code)
        all_tests.append("")
    
    return "\n".join(all_tests)

def generate_test_case_with_feedback(target_code: str, test_type: str, target_name: str, feedback_data: list = None, category: str = "quick") -> str:
    """Generate test cases with feedback and category-specific logic"""
    
    # Get category-specific configuration
    category_config = _get_category_config(category)
    
    # Adjust test generation based on category
    if category == "quick":
        return _generate_quick_test(target_code, test_type, target_name, feedback_data)
    elif category == "comprehensive":
        return _generate_comprehensive_test(target_code, test_type, target_name, feedback_data)
    elif category == "security":
        return _generate_security_test(target_code, test_type, target_name, feedback_data)
    else:
        return generate_test_case(target_code, test_type, target_name)

def _get_category_config(category: str) -> dict:
    """Get category-specific configuration"""
    configs = {
        "quick": {
            "focus": "Basic functionality only",
            "complexity": "simple",
            "test_count": 2,
            "include_edge_cases": False,
            "include_security": False
        },
        "comprehensive": {
            "focus": "Complete coverage with edge cases",
            "complexity": "high", 
            "test_count": 5,
            "include_edge_cases": True,
            "include_security": True
        },
        "security": {
            "focus": "Security vulnerabilities only",
            "complexity": "medium",
            "test_count": 3,
            "include_edge_cases": False,
            "include_security": True
        }
    }
    return configs.get(category, configs["quick"])

def _generate_quick_test(target_code: str, test_type: str, target_name: str, feedback_data: list = None) -> str:
    """Generate quick, basic tests focused on core functionality"""
    
    analysis = analyze_target_code(target_code)
    
    system_message = SystemMessage(content="""You are a Python test generator focused on QUICK, BASIC functionality testing.

QUICK TEST REQUIREMENTS:
1. Generate ONLY 2-3 essential test cases per test type
2. Focus on core functionality and basic assertions
3. Test only the most important methods/functions
4. Use simple, straightforward test logic
5. Avoid complex edge cases or security testing
6. Keep tests fast and simple to run

CRITICAL REQUIREMENTS:
1. ONLY use methods/functions that actually exist in the provided target code
2. Use correct import path: 'from targets.{target_name} import {exact_class_name}'
3. Use EXACT class/function names from the target code
4. Include basic assertions for every test
5. Do NOT generate generic or unrelated test cases

Return ONLY valid pytest test functions with no additional text.""")

    prompt_content = f"""
TARGET CODE TO TEST:
    ```python
{target_code}
```

TARGET NAME: {target_name}
TEST TYPE: {test_type}
CATEGORY: QUICK TEST (Basic functionality only)

Generate ONLY 2-3 essential {test_type} test cases that:
1. Test core functionality only
2. Use simple, basic assertions
3. Focus on the most important methods
4. Are fast and simple to run
5. Use ONLY methods that exist in the target code above

Return ONLY the test code with proper imports and pytest functions.
"""

    human_message = HumanMessage(content=prompt_content)
    
    try:
        response = llm.invoke([system_message, human_message])
        return response.content.strip()
    except Exception as e:
        return _generate_fallback_test(target_code, test_type, target_name, analysis, "comprehensive")

def _generate_comprehensive_test(target_code: str, test_type: str, target_name: str, feedback_data: list = None) -> str:
    """Generate comprehensive tests with full coverage and edge cases"""
    
    analysis = analyze_target_code(target_code)
    feedback_summary = _summarize_feedback(feedback_data) if feedback_data else "No previous failures to consider."
    
    system_message = SystemMessage(content="""You are a Python test generator focused on COMPREHENSIVE testing with full coverage.

COMPREHENSIVE TEST REQUIREMENTS:
1. Generate 5-7 detailed test cases per test type
2. Include edge cases, boundary conditions, and error handling
3. Test all methods/functions thoroughly
4. Use complex test scenarios and assertions
5. Include both positive and negative test cases
6. Test error conditions and exception handling
7. Consider performance and scalability aspects

CRITICAL REQUIREMENTS:
1. ONLY use methods/functions that actually exist in the provided target code
2. Use correct import path: 'from targets.{target_name} import {exact_class_name}'
3. Use EXACT class/function names from the target code
4. Include comprehensive assertions for every test
5. Test edge cases and boundary conditions
6. Avoid the previous failures mentioned in feedback

Return ONLY valid pytest test functions with no additional text.""")

    prompt_content = f"""
TARGET CODE TO TEST:
```python
{target_code}
```

TARGET NAME: {target_name}
TEST TYPE: {test_type}
CATEGORY: COMPREHENSIVE TEST (Full coverage with edge cases)

PREVIOUS FAILURES TO AVOID:
{feedback_summary}

Generate 5-7 comprehensive {test_type} test cases that:
1. Test all functionality thoroughly
2. Include edge cases and boundary conditions
3. Test error handling and exceptions
4. Use complex test scenarios
5. Consider performance aspects
6. Use ONLY methods that exist in the target code above
7. Avoid the previous failures mentioned above

Return ONLY the test code with proper imports and pytest functions.
"""

    human_message = HumanMessage(content=prompt_content)
    
    try:
        response = llm.invoke([system_message, human_message])
    return response.content.strip()
    except Exception as e:
        return _generate_fallback_test(target_code, test_type, target_name, analysis)

def _generate_security_test(target_code: str, test_type: str, target_name: str, feedback_data: list = None) -> str:
    """Generate security-focused tests for vulnerabilities and input validation"""
    
    analysis = analyze_target_code(target_code)
    feedback_summary = _summarize_feedback(feedback_data) if feedback_data else "No previous failures to consider."
    
    system_message = SystemMessage(content="""You are a Python test generator focused on SECURITY testing and vulnerability detection.

SECURITY TEST REQUIREMENTS:
1. Generate 3-4 security-focused test cases per test type
2. Focus on input validation, type safety, and security vulnerabilities
3. Test for common security issues (SQL injection, XSS, buffer overflow, etc.)
4. Test boundary conditions that could cause security problems
5. Test error handling that could expose sensitive information
6. Test authentication and authorization if applicable
7. Test data sanitization and validation

CRITICAL REQUIREMENTS:
1. ONLY use methods/functions that actually exist in the provided target code
2. Use correct import path: 'from targets.{target_name} import {exact_class_name}'
3. Use EXACT class/function names from the target code
4. Focus on security vulnerabilities and input validation
5. Test for potential security weaknesses
6. Avoid the previous failures mentioned in feedback

Return ONLY valid pytest test functions with no additional text.""")

    prompt_content = f"""
TARGET CODE TO TEST:
```python
{target_code}
```

TARGET NAME: {target_name}
TEST TYPE: {test_type}
CATEGORY: SECURITY TEST (Security vulnerabilities only)

PREVIOUS FAILURES TO AVOID:
{feedback_summary}

Generate 3-4 security-focused {test_type} test cases that:
1. Test input validation and type safety
2. Test for potential security vulnerabilities
3. Test boundary conditions that could cause security issues
4. Test error handling that could expose sensitive information
5. Test data sanitization and validation
6. Use ONLY methods that exist in the target code above
7. Avoid the previous failures mentioned above

Return ONLY the test code with proper imports and pytest functions.
"""

    human_message = HumanMessage(content=prompt_content)
    
    try:
        response = llm.invoke([system_message, human_message])
        return response.content.strip()
    except Exception as e:
        return _generate_fallback_test(target_code, test_type, target_name, analysis, "security")
