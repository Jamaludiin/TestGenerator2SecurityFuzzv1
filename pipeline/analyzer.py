"""
Test Analyzer
Extracts and analyzes test failures for feedback loop
"""

import os
import re
from typing import List, Dict, Any
from pathlib import Path
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv()
groq_api_key = os.getenv('GROQ_API_KEY')
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.3,
    max_tokens=2048,
    timeout=10,
    max_retries=2,
)


def extract_failures(test_path: str = "tests/") -> List[Dict[str, Any]]:
    """
    Extract test failures from pytest output and cache files
    
    Args:
        test_path: Path to test directory
        
    Returns:
        List of failure information dictionaries
    """
    failures = []
    
    # Check for pytest cache files
    pytest_cache_dir = Path(".pytest_cache")
    if pytest_cache_dir.exists():
        # Check lastfailed file
        lastfailed_file = pytest_cache_dir / "v" / "cache" / "lastfailed"
        if lastfailed_file.exists():
            try:
                with open(lastfailed_file, "r") as f:
                    failed_tests = f.read()
                    # Parse failed test names
                    for line in failed_tests.split('\n'):
                        if line.strip():
                            failures.append({
                                "test_name": line.strip(),
                                "type": "pytest_cache",
                                "error": "Failed in previous run"
                            })
            except Exception as e:
                print(f"❌ Error reading pytest cache: {e}")
    
    # Also check for any .pyc files that might indicate test issues
    for pyc_file in Path(test_path).rglob("*.pyc"):
        failures.append({
            "test_name": str(pyc_file),
            "type": "compilation_error",
            "error": "Compiled bytecode found - potential import issues"
        })
    
    return failures


def analyze_test_output(output: str) -> List[Dict[str, Any]]:
    """
    Parse pytest output to extract failure information
    
    Args:
        output: Raw pytest output string
        
    Returns:
        List of parsed failure information
    """
    failures = []
    
    # Common pytest failure patterns
    patterns = [
        r"FAILED\s+([^\s]+)::([^\s]+)\s+-(.+)",
        r"ERROR\s+([^\s]+)::([^\s]+)\s+-(.+)",
        r"AssertionError: (.+)",
        r"TypeError: (.+)",
        r"ValueError: (.+)",
        r"AttributeError: (.+)"
    ]
    
    for pattern in patterns:
        matches = re.findall(pattern, output, re.MULTILINE)
        for match in matches:
            if len(match) == 3:  # File::Test::Error format
                failures.append({
                    "test_file": match[0],
                    "test_name": match[1],
                    "error": match[2].strip(),
                    "type": "assertion_error"
                })
            elif len(match) == 1:  # Just error message
                failures.append({
                    "test_name": "Unknown",
                    "error": match[0].strip(),
                    "type": "runtime_error"
                })
    
    return failures


def categorize_failures(failures: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
    """
    Categorize failures by type for better feedback generation
    
    Args:
        failures: List of failure dictionaries
        
    Returns:
        Dictionary of failures categorized by type
    """
    categories = {
        "assertion_errors": [],
        "type_errors": [],
        "import_errors": [],
        "runtime_errors": [],
        "other": []
    }
    
    for failure in failures:
        error_msg = failure.get("error", "").lower()
        
        if "assert" in error_msg or "expected" in error_msg:
            categories["assertion_errors"].append(failure)
        elif "type" in error_msg:
            categories["type_errors"].append(failure)
        elif "import" in error_msg or "module" in error_msg:
            categories["import_errors"].append(failure)
        elif any(keyword in error_msg for keyword in ["attribute", "index", "key"]):
            categories["runtime_errors"].append(failure)
        else:
            categories["other"].append(failure)
    
    return categories


def generate_failure_summary(failures: List[Dict[str, Any]]) -> str:
    """
    Generate a human-readable summary of test failures
    
    Args:
        failures: List of failure dictionaries
        
    Returns:
        Formatted failure summary string
    """
    if not failures:
        return "✅ No failures detected"
    
    summary = f"❌ Found {len(failures)} test failure(s):\n\n"
    
    categories = categorize_failures(failures)
    
    for category, category_failures in categories.items():
        if category_failures:
            summary += f"📋 {category.replace('_', ' ').title()} ({len(category_failures)}):\n"
            for failure in category_failures:
                test_name = failure.get("test_name", "Unknown")
                error = failure.get("error", "Unknown error")
                summary += f"  • {test_name}: {error[:100]}...\n" if len(error) > 100 else f"  • {test_name}: {error}\n"
            summary += "\n"
    
    return summary


def extract_security_vulnerabilities(failures: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Identify potential security vulnerabilities from test failures
    
    Args:
        failures: List of failure dictionaries
        
    Returns:
        List of potential security issues
    """
    security_issues = []
    
    security_keywords = [
        "injection", "overflow", "underflow", "race condition",
        "privilege escalation", "information disclosure", "denial of service",
        "buffer overflow", "format string", "sql injection", "xss"
    ]
    
    for failure in failures:
        error_msg = failure.get("error", "").lower()
        
        for keyword in security_keywords:
            if keyword in error_msg:
                security_issues.append({
                    "test_name": failure.get("test_name", "Unknown"),
                    "vulnerability_type": keyword,
                    "error": failure.get("error", ""),
                    "severity": "high" if keyword in ["overflow", "injection"] else "medium"
                })
                break
    
    return security_issues


def explain_test_results_with_llm(test_results: List[Dict[str, Any]]) -> str:
    """
    Use LLM to explain test results in a clear, structured, markdown format.
    """
    # Prepare a summary string for the LLM
    summary_lines = []
    for result in test_results:
        summary_lines.append(f"Test File: {result.get('test_file')}")
        summary_lines.append(f"  Passed: {result.get('passed')}")
        summary_lines.append(f"  Return Code: {result.get('return_code')}")
        if result.get('stdout'):
            summary_lines.append(f"  STDOUT: {result.get('stdout')[:300]}")
        if result.get('stderr'):
            summary_lines.append(f"  STDERR: {result.get('stderr')[:300]}")
        summary_lines.append("")
    summary_text = "\n".join(summary_lines)

    prompt = f"""
You are a senior Python developer and test analyst.

Here are the results of several Python test files. For each, explain what happened, highlight any failures, and suggest possible causes or next steps. Format your answer as markdown with bullet points and clear sections. Be concise but informative.

Test Results:
{summary_text}
"""
    messages = [
        SystemMessage(content="You are a helpful Python test analyst."),
        HumanMessage(content=prompt)
    ]
    try:
        response = llm.invoke(messages)
        return response.content.strip()
    except Exception as e:
        return f"❌ LLM explanation failed: {e}"


if __name__ == "__main__":
    # Test the analyzer
    failures = extract_failures("tests/")
    print("Extracted failures:", failures)
    
    summary = generate_failure_summary(failures)
    print("\nFailure summary:")
    print(summary) 