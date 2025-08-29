#!/usr/bin/env python3
"""
Test Executor Demo
Shows different test execution options and allows selection
"""

import os
import sys
from pathlib import Path

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from pipeline.executor import TestExecutor
from pipeline.analyzer import analyze_test_output, generate_failure_summary

def show_executor_options():
    """Show available test executor options"""
    print("🧪 Test Executor Options")
    print("=" * 50)
    print("1. Basic Execution (default)")
    print("   - Timeout: 60 seconds")
    print("   - Max failures: 5")
    print("   - Verbose output")
    print()
    print("2. Fast Execution")
    print("   - Timeout: 30 seconds")
    print("   - Max failures: 3")
    print("   - Quick feedback")
    print()
    print("3. Comprehensive Execution")
    print("   - Timeout: 120 seconds")
    print("   - Max failures: 10")
    print("   - With coverage analysis")
    print()
    print("4. Debug Execution")
    print("   - Timeout: 300 seconds")
    print("   - Max failures: 1")
    print("   - Detailed output")
    print()

def create_sample_tests():
    """Create sample test files for demonstration"""
    tests_dir = Path("tests")
    tests_dir.mkdir(exist_ok=True)
    
    # Create a simple test file
    test_content = """
import pytest
from targets.inc import inc

def test_inc_positive():
    assert inc(4) == 5

def test_inc_negative():
    assert inc(-1) == 0

def test_inc_edge_case():
    assert inc(0) == 1

def test_inc_error():
    with pytest.raises(TypeError):
        inc("invalid")
"""
    
    test_file = tests_dir / "test_demo.py"
    with open(test_file, "w") as f:
        f.write(test_content.strip())
    
    print(f"✅ Created demo test file: {test_file}")
    return str(test_file)

def run_basic_execution(test_file):
    """Run with basic execution settings"""
    print("\n🔧 Basic Execution")
    print("-" * 30)
    
    executor = TestExecutor(
        timeout=60,
        max_failures=5,
        verbose=True,
        capture_output=True
    )
    
    result = executor.run_single_test(test_file)
    
    print(f"Test File: {result['test_file']}")
    print(f"Passed: {result['passed']}")
    print(f"Return Code: {result['return_code']}")
    print(f"Timeout: {result['timeout']}")
    
    if result['stdout']:
        print("\n📤 STDOUT:")
        print(result['stdout'])
    
    if result['stderr']:
        print("\n📤 STDERR:")
        print(result['stderr'])
    
    return result

def run_fast_execution(test_file):
    """Run with fast execution settings"""
    print("\n⚡ Fast Execution")
    print("-" * 30)
    
    executor = TestExecutor(
        timeout=30,
        max_failures=3,
        verbose=False,
        capture_output=True
    )
    
    result = executor.run_single_test(test_file)
    
    print(f"Test File: {result['test_file']}")
    print(f"Passed: {result['passed']}")
    print(f"Return Code: {result['return_code']}")
    
    return result

def run_comprehensive_execution(test_file):
    """Run with comprehensive execution settings"""
    print("\n📊 Comprehensive Execution")
    print("-" * 30)
    
    executor = TestExecutor(
        timeout=120,
        max_failures=10,
        verbose=True,
        capture_output=True
    )
    
    # Run with coverage
    coverage_result = executor.run_tests_with_coverage([test_file])
    
    print(f"Test Results: {coverage_result['test_results']}")
    print(f"Coverage: {coverage_result['coverage']['percentage']}%")
    
    if coverage_result['output']:
        print("\n📤 Coverage Output:")
        print(coverage_result['output'])
    
    return coverage_result

def run_debug_execution(test_file):
    """Run with debug execution settings"""
    print("\n🐛 Debug Execution")
    print("-" * 30)
    
    executor = TestExecutor(
        timeout=300,
        max_failures=1,
        verbose=True,
        capture_output=True
    )
    
    result = executor.run_single_test(test_file)
    
    print(f"Test File: {result['test_file']}")
    print(f"Passed: {result['passed']}")
    print(f"Return Code: {result['return_code']}")
    
    # Analyze the output
    if result['stdout'] or result['stderr']:
        full_output = result['stdout'] + "\n" + result['stderr']
        failures = analyze_test_output(full_output)
        summary = generate_failure_summary(failures)
        
        print("\n📊 Analysis:")
        print(summary)
    
    return result

def main():
    """Main function to demonstrate test executor options"""
    print("🧪 Test Executor Demo")
    print("=" * 50)
    
    # Create sample test
    test_file = create_sample_tests()
    
    # Show options
    show_executor_options()
    
    # Get user choice
    try:
        choice = int(input("Select execution mode (1-4): "))
        
        if choice == 1:
            result = run_basic_execution(test_file)
        elif choice == 2:
            result = run_fast_execution(test_file)
        elif choice == 3:
            result = run_comprehensive_execution(test_file)
        elif choice == 4:
            result = run_debug_execution(test_file)
        else:
            print("❌ Invalid choice, using basic execution")
            result = run_basic_execution(test_file)
        
        print(f"\n✅ Execution completed!")
        print(f"📁 Test file: {test_file}")
        
    except ValueError:
        print("❌ Invalid input, using basic execution")
        result = run_basic_execution(test_file)
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main() 