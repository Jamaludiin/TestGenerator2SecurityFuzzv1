#!/usr/bin/env python3
"""
LLMFuzzTestGen Demo
Demonstrates the project structure and basic functionality
"""

import os
import sys
from pathlib import Path

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def show_project_structure():
    """Display the project structure"""
    print("🏗️  LLMFuzzTestGen Project Structure")
    print("=" * 50)
    
    structure = """
LLMFuzzTestGen/
├── agents/                    # LLM-powered agents
│   ├── input_value_generator.py    # Generates test inputs
│   ├── test_case_generator.py      # Generates test code
│   ├── formatter.py               # Formats and validates code
│   └── test_analyzer.py           # Analyzes test results
├── pipeline/                   # Core pipeline components
│   ├── orchestrator.py            # Coordinates the entire pipeline
│   ├── executor.py               # Runs pytest and captures results
│   └── analyzer.py               # Extracts and processes failures
├── targets/                    # Functions under test
│   └── inc.py                   # Example target function
├── tests/                      # Generated test files
├── utils/                      # Utility functions
│   └── file_utils.py            # File I/O operations
├── main_improved.py            # Main entry point
├── requirements.txt             # Dependencies
└── README.md                   # Documentation
    """
    
    print(structure)

def test_basic_imports():
    """Test basic imports without LLM dependencies"""
    print("\n🧪 Testing Basic Imports")
    print("-" * 30)
    
    try:
        # Test file utilities
        from utils.file_utils import read_code, append_to_file
        print("✅ File utilities imported successfully")
        
        # Test formatter
        from agents.formatter import format_test_code, validate_test_structure
        print("✅ Formatter imported successfully")
        
        # Test pipeline components
        from pipeline.analyzer import extract_failures, categorize_failures
        print("✅ Analyzer imported successfully")
        
        # Test executor
        from pipeline.executor import run_pytest
        print("✅ Executor imported successfully")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def test_target_function():
    """Test the target function"""
    print("\n🎯 Testing Target Function")
    print("-" * 30)
    
    try:
        from targets.inc import inc, dec
        
        # Test basic functionality
        assert inc(1) == 2, "inc(1) should return 2"
        assert inc(0) == 1, "inc(0) should return 1"
        assert inc(-1) == 0, "inc(-1) should return 0"
        
        assert dec(2) == 1, "dec(2) should return 1"
        assert dec(1) == 0, "dec(1) should return 0"
        assert dec(0) == -1, "dec(0) should return -1"
        
        print("✅ Target functions work correctly")
        return True
        
    except Exception as e:
        print(f"❌ Target function error: {e}")
        return False

def test_formatter():
    """Test the code formatter"""
    print("\n🔧 Testing Code Formatter")
    print("-" * 30)
    
    try:
        from agents.formatter import format_test_code, validate_test_structure
        
        # Test with sample code
        sample_code = """
        Here's a test case:
        
        def test_inc_positive():
            assert inc(4) == 5
        """
        
        formatted = format_test_code(sample_code)
        print("✅ Code formatting works")
        
        validation = validate_test_structure(formatted)
        print(f"✅ Code validation works: {validation['is_valid_syntax']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Formatter error: {e}")
        return False

def show_usage_examples():
    """Show usage examples"""
    print("\n📖 Usage Examples")
    print("-" * 30)
    
    examples = """
1. Interactive Mode:
   python main_improved.py

2. Batch Mode:
   python main_improved.py --target targets/inc.py --iterations 3

3. Validate Tests:
   python main_improved.py --validate

4. Setup Environment:
   python main_improved.py --setup

5. Run Import Tests:
   python tests/test_import_fix.py
    """
    
    print(examples)

def show_next_steps():
    """Show next steps for setup"""
    print("\n🚀 Next Steps")
    print("-" * 30)
    
    steps = """
1. Install dependencies:
   pip install -r requirements.txt

2. Create .env file with your API keys:
   LLM_PROVIDER=groq
   GROQ_API_KEY=your-groq-api-key-here
   OPENAI_API_KEY=your-openai-api-key-here

3. Run the demo:
   python demo.py

4. Start testing:
   python main_improved.py
    """
    
    print(steps)

def main():
    """Main demo function"""
    print("🎯 LLMFuzzTestGen Demo")
    print("=" * 50)
    
    # Show project structure
    show_project_structure()
    
    # Test basic functionality
    tests = [
        test_basic_imports,
        test_target_function,
        test_formatter
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print(f"\n📊 Demo Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("✅ All basic functionality works!")
    else:
        print("❌ Some tests failed. Check your setup.")
    
    # Show usage examples
    show_usage_examples()
    
    # Show next steps
    show_next_steps()
    
    print("\n🎉 Demo complete! Ready to start testing with LLMs.")

if __name__ == "__main__":
    main() 