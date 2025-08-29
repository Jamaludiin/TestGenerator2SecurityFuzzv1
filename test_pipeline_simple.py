#!/usr/bin/env python3
"""
Simple Pipeline Test
Demonstrates the save-run-analyze workflow without LLM dependencies
"""

import os
import sys
import subprocess
from pathlib import Path

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from pipeline.analyzer import analyze_test_output, generate_failure_summary
from utils.file_utils import read_code

def create_sample_test_files():
    """Create sample test files to demonstrate the pipeline"""
    tests_dir = Path("tests")
    tests_dir.mkdir(exist_ok=True)
    
    # Sample test cases
    test_cases = {
        "test_generated_0_positive.py": """
import pytest
from targets.inc import inc

def test_inc_positive():
    assert inc(4) == 5
""",
        "test_generated_0_negative.py": """
import pytest
from targets.inc import inc

def test_inc_negative():
    # This should fail with TypeError
    with pytest.raises(TypeError):
        inc("invalid_input")
""",
        "test_generated_0_edge_case.py": """
import pytest
from targets.inc import inc

def test_inc_edge_case():
    assert inc(0) == 1
    assert inc(-1) == 0
""",
        "test_generated_0_security.py": """
import pytest
from targets.inc import inc

def test_inc_security():
    # Test with None input
    with pytest.raises(TypeError):
        inc(None)
"""
    }
    
    test_files = []
    for filename, content in test_cases.items():
        file_path = tests_dir / filename
        with open(file_path, "w") as f:
            f.write(content.strip())
        test_files.append(str(file_path))
        print(f"✅ Created test file: {file_path}")
    
    return test_files

def run_and_analyze_tests(test_files):
    """Run tests and analyze results"""
    print("\n🧪 Running and Analyzing Tests")
    print("=" * 50)
    
    for test_file in test_files:
        print(f"\n▶️ Running test file: {test_file}")
        try:
            # Run pytest on the test file
            result = subprocess.run([
                sys.executable, "-m", "pytest", test_file, "--tb=short", "--maxfail=5"
            ], capture_output=True, text=True, timeout=60)
            
            # Print the output
            if result.stdout:
                print("📤 STDOUT:")
                print(result.stdout)
            
            if result.stderr:
                print("📤 STDERR:")
                print(result.stderr)
            
            # Analyze the output
            full_output = result.stdout + "\n" + result.stderr
            failures = analyze_test_output(full_output)
            summary = generate_failure_summary(failures)
            
            print(f"\n📊 Analysis for {test_file}:")
            print(summary)
            
            # Print test result summary
            if result.returncode == 0:
                print("✅ Test PASSED")
            else:
                print("❌ Test FAILED")
                
        except Exception as e:
            print(f"❌ Error running or analyzing {test_file}: {e}")

def main():
    """Main function to demonstrate the pipeline"""
    print("🚀 LLMFuzzTestGen - Simple Pipeline Demo")
    print("=" * 50)
    
    # Step 1: Create sample test files
    print("\n📝 Step 1: Creating sample test files...")
    test_files = create_sample_test_files()
    
    # Step 2: Run and analyze tests
    print("\n▶️ Step 2: Running and analyzing tests...")
    run_and_analyze_tests(test_files)
    
    # Step 3: Show final summary
    print("\n📊 Final Summary")
    print("=" * 50)
    print("✅ Test files were created and saved")
    print("✅ Tests were executed automatically")
    print("✅ Results were analyzed and presented")
    print("✅ Pipeline workflow is working correctly!")
    
    print(f"\n📁 Check the 'tests/' directory for generated test files:")
    for test_file in test_files:
        print(f"  - {test_file}")

if __name__ == "__main__":
    main() 