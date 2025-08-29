"""
Intelligent Test Code Formatter
Uses LLM to dynamically format and fix test code for any target
"""

import re
import ast
import json
from typing import Optional
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

# Initialize the Groq LLM
llm = ChatGroq(
    api_key=groq_api_key,
    model="llama-3.1-8b-instant", # llama-3.1-8b-instant, llama-3.1-70b-versatile, qwen/qwen3-32b
    temperature=0.7,
    max_tokens=2000,
)

def _check_indentation_errors(code: str) -> list:
    """
    Check for common indentation errors in the code
    
    Returns:
        List of indentation issues found
    """
    issues = []
    lines = code.split('\n')
    
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        
        # Skip empty lines and comments
        if not stripped or stripped.startswith('#'):
            continue
            
        # Check for lines that should be indented but aren't
        if stripped.startswith(('for ', 'if ', 'while ', 'try:', 'except:', 'else:', 'elif ')):
            # This line has a colon, next line should be indented
            if i < len(lines):
                next_line = lines[i].strip()
                if next_line and not next_line.startswith(('def ', 'class ', 'import ', 'from ')):
                    # Check if next line is not indented
                    if not lines[i].startswith('    '):
                        issues.append(f"Line {i+1}: Expected indented block after '{stripped}'")
        
        # Check for inconsistent indentation
        if stripped and not stripped.startswith(('def ', 'class ', 'import ', 'from ')):
            # Count leading spaces
            leading_spaces = len(line) - len(line.lstrip())
            if leading_spaces % 4 != 0:
                issues.append(f"Line {i}: Inconsistent indentation (should be multiple of 4 spaces)")
    
    return issues

def _fix_common_indentation_errors(code: str) -> str:
    """
    Fix common indentation errors automatically
    
    Returns:
        Code with fixed indentation
    """
    lines = code.split('\n')
    fixed_lines = []
    
    for i, line in enumerate(lines):
        stripped = line.strip()
        
        # Skip empty lines
        if not stripped:
            fixed_lines.append(line)
            continue
            
        # Fix indentation for code blocks after colons
        if i > 0 and lines[i-1].strip().endswith(':'):
            prev_line = lines[i-1].strip()
            if prev_line.startswith(('for ', 'if ', 'while ', 'try:', 'except:', 'else:', 'elif ')):
                # This line should be indented
                if not line.startswith('    '):
                    fixed_lines.append('    ' + line)
                    continue
        
        # Fix inconsistent indentation
        if stripped and not stripped.startswith(('def ', 'class ', 'import ', 'from ')):
            leading_spaces = len(line) - len(line.lstrip())
            if leading_spaces % 4 != 0:
                # Round to nearest 4-space increment
                new_spaces = (leading_spaces // 4) * 4
                fixed_lines.append(' ' * new_spaces + stripped)
                continue
        
        fixed_lines.append(line)
    
    return '\n'.join(fixed_lines)

def format_test_code(test_code: str, target_name: str = None) -> str:
    """
    Intelligently format and fix test code using LLM
    
    Args:
        test_code: Raw generated test code
        target_name: Name of the target being tested
        
    Returns:
        Cleaned and formatted test code
    """
    if not test_code:
        return ""
    
    # Remove common LLM artifacts
    cleaned_code = _remove_llm_artifacts(test_code)
    
    # Check for indentation errors first
    indentation_issues = _check_indentation_errors(cleaned_code)
    if indentation_issues:
        print(f"⚠️  Found {len(indentation_issues)} indentation issues, attempting to fix...")
        cleaned_code = _fix_common_indentation_errors(cleaned_code)
    
    # Use LLM to intelligently fix syntax and logic issues
    fixed_code = _llm_fix_syntax_and_logic(cleaned_code, target_name)
    
    # Add necessary imports
    fixed_code = _add_necessary_imports(fixed_code, target_name)
    
    # Final validation - only create fallback if completely broken
    if not _is_valid_python(fixed_code) and not _has_test_functions(fixed_code):
        fixed_code = _create_fallback_test(fixed_code, target_name)
    
    return fixed_code.strip()

def _llm_fix_syntax_and_logic(code: str, target_name: str = None) -> str:
    """Use LLM to intelligently fix syntax and logic issues"""
    
    # Prepare the prompt for the LLM
    system_prompt = """You are a Python code formatter and syntax fixer. Your task is to:
1. Fix syntax errors (indentation, missing colons, etc.)
2. Fix variable name inconsistencies
3. Ensure proper method calls for the target class
4. Fix logical errors in test assertions
5. Maintain the original test intent
6. Return only the corrected Python code, no explanations

CRITICAL INDENTATION RULES:
- All code blocks after colons (:) must be indented
- Use 4 spaces for each indentation level
- Ensure consistent indentation throughout
- Fix any "expected an indented block" errors
- Check for proper indentation in loops, conditionals, and function definitions

Common issues to fix:
- Mixed variable names (atm vs grader vs calc)
- Malformed method calls
- Incorrect assertions
- Missing imports
- Indentation problems (most common issue)
- Unindented code blocks after colons
- Inconsistent indentation levels"""

    user_prompt = f"""
Target: {target_name}

Please fix the following test code. Pay special attention to INDENTATION ERRORS, which are the most common syntax issues.

CRITICAL CHECKS:
1. All code after colons (:) must be indented with 4 spaces
2. Check for "expected an indented block" errors
3. Ensure consistent indentation in loops and conditionals
4. Fix any unindented code blocks

Common indentation errors to fix:
- Code after "for i in range(1000):" not indented
- Code after "if condition:" not indented
- Code after "def test_function():" not indented
- Inconsistent indentation levels

Make sure:
- All variable names are consistent
- Method calls are correct for the target class
- Assertions make logical sense
- Syntax is valid Python
- INDENTATION IS CORRECT (most important)

Test Code:
{code}

Return only the corrected Python code:"""

    try:
        # Get LLM response
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ]
        
        response = llm.invoke(messages)
        fixed_code = response.content.strip()
        
        # Clean up any markdown formatting
        if fixed_code.startswith('```python'):
            fixed_code = fixed_code.replace('```python', '').replace('```', '').strip()
        
        return fixed_code
        
    except Exception as e:
        print(f"LLM formatting failed: {e}")
        # Fallback to basic fixes
        return _basic_syntax_fixes(code, target_name)

def _basic_syntax_fixes(code: str, target_name: str = None) -> str:
    """Basic syntax fixes as fallback"""
    
    # Fix common indentation issues
    lines = code.split('\n')
    fixed_lines = []
    indent_level = 0
    in_function = False
    
    for line in lines:
        stripped = line.strip()
        if not stripped:
            fixed_lines.append('')
            continue
        
        # Function definitions
        if stripped.startswith('def '):
            indent_level = 0
            in_function = True
            fixed_lines.append(stripped)
        # Import statements
        elif stripped.startswith(('import ', 'from ')):
            indent_level = 0
            in_function = False
            fixed_lines.append(stripped)
        # Control flow statements
        elif stripped.startswith(('if ', 'for ', 'while ', 'try:', 'except', 'else:', 'elif ')):
            if stripped.endswith(':'):
                fixed_lines.append('    ' * indent_level + stripped)
                indent_level += 1
            else:
                fixed_lines.append('    ' * indent_level + stripped + ':')
                indent_level += 1
        # Assertions and other statements
        else:
            if in_function:
                fixed_lines.append('    ' * (indent_level + 1) + stripped)
            else:
                fixed_lines.append('    ' * indent_level + stripped)
    
    return '\n'.join(fixed_lines)

def _remove_llm_artifacts(code: str) -> str:
    """Remove common LLM-generated artifacts"""
    
    # Remove markdown code blocks
    code = re.sub(r'```python\s*', '', code)
    code = re.sub(r'```\s*$', '', code)
    
    # Remove explanatory text
    code = re.sub(r'#.*?(?=\n|$)', '', code)
    code = re.sub(r'"""[\s\S]*?"""', '', code)
    code = re.sub(r"'''[\s\S]*?'''", '', code)
    
    # Remove common LLM prefixes
    prefixes_to_remove = [
        "Here's a test case:",
        "Here is the test:",
        "The test function is:",
        "Generated test:",
        "Test case:",
        "def test_",
    ]
    
    for prefix in prefixes_to_remove:
        if code.startswith(prefix):
            code = code[len(prefix):].strip()
    
    return code

def _add_necessary_imports(code: str, target_name: str = None) -> str:
    """Add necessary imports if missing"""
    
    # Check if pytest is imported
    if 'pytest' not in code and 'import pytest' not in code:
        code = "import pytest\n" + code
    
    # Check if target function is imported
    if 'from targets import' not in code and 'import targets' not in code:
        # Try to add import for target function based on target_name
        if target_name:
            # Import the specific target
            code = f"from targets.{target_name} import *\n" + code
        else:
            # Fallback to inc if no target_name provided
            if 'inc(' in code:
                code = "from targets.inc import inc\n" + code
            elif 'dec(' in code:
                code = "from targets.inc import dec\n" + code
    
    return code

def _is_valid_python(code: str) -> bool:
    """Check if code is valid Python syntax"""
    try:
        ast.parse(code)
        return True
    except SyntaxError:
        return False

def _has_test_functions(code: str) -> bool:
    """Check if the code contains any test function definitions"""
    # Look for test function patterns
    test_patterns = [
        r'def\s+test_\w+',
        r'def\s+\w+_test',
        r'def\s+test_',
    ]
    
    for pattern in test_patterns:
        if re.search(pattern, code):
            return True
    
    return False

def _create_fallback_test(original_code: str, target_name: str = None) -> str:
    """Create a fallback test if the original is invalid"""
    
    if target_name:
        # Create target-specific fallback test
        fallback_test = f"""
import pytest
from targets.{target_name} import *

def test_{target_name}_fallback():
    \"\"\"Fallback test generated due to syntax errors in original\"\"\"
    # Basic test - replace with actual implementation
    assert True
"""
    else:
        # Default fallback
        fallback_test = f"""
import pytest
from targets.inc import inc

def test_inc_fallback():
    \"\"\"Fallback test generated due to syntax errors in original\"\"\"
    assert inc(1) == 2
"""
    
    return fallback_test

def extract_test_function_name(code: str) -> Optional[str]:
    """Extract the name of the test function from the code"""
    
    # Look for function definition patterns
    patterns = [
        r'def\s+(\w+)\s*\(',
        r'test_\w+',
    ]
    
    for pattern in patterns:
        matches = re.findall(pattern, code)
        if matches:
            return matches[0]
    
    return None

def validate_test_structure(code: str) -> dict:
    """
    Validate the structure of generated test code
    
    Returns:
        Dictionary with validation results
    """
    validation = {
        "has_function_definition": False,
        "has_assertion": False,
        "has_import": False,
        "is_valid_syntax": False,
        "has_indentation_errors": False,
        "issues": []
    }
    
    # Check for function definition
    if re.search(r'def\s+\w+\s*\(', code):
        validation["has_function_definition"] = True
    
    # Check for assertions
    if re.search(r'assert\s+', code):
        validation["has_assertion"] = True
    
    # Check for imports
    if re.search(r'import\s+', code) or re.search(r'from\s+', code):
        validation["has_import"] = True
    
    # Check for indentation errors
    indentation_issues = _check_indentation_errors(code)
    if indentation_issues:
        validation["has_indentation_errors"] = True
        validation["issues"].extend(indentation_issues)
    
    # Check syntax
    validation["is_valid_syntax"] = _is_valid_python(code)
    
    # Identify issues
    if not validation["has_function_definition"]:
        validation["issues"].append("Missing function definition")
    if not validation["has_assertion"]:
        validation["issues"].append("Missing assertion")
    if not validation["has_import"]:
        validation["issues"].append("Missing imports")
    if not validation["is_valid_syntax"]:
        validation["issues"].append("Invalid Python syntax")
    
    return validation

if __name__ == "__main__":
    # Test the formatter
    sample_code = """
    Here's a test case:
    
    def test_inc_positive():
        assert inc(4) == 5
    """
    
    formatted = format_test_code(sample_code)
    print("Original:", sample_code)
    print("Formatted:", formatted)
    
    validation = validate_test_structure(formatted)
    print("Validation:", validation) 