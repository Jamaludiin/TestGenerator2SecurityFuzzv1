#!/usr/bin/env python3
"""
LLMFuzzTestGen - Main Entry Point
A modular, command-line tool that automates Python unit test generation using Large Language Models (LLMs)
"""
# run like thus python3 main_improved.py

import os
import sys
import argparse
from pathlib import Path
from typing import List

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from pipeline.orchestrator import run_pipeline, TestPipelineOrchestrator
from utils.file_utils import read_code
from agents.formatter import format_test_code, validate_test_structure


def setup_environment():
    """Setup environment and check dependencies"""
    print("🔧 Setting up LLMFuzzTestGen environment...")
    
    # Check for required files
    required_files = [
        "requirements.txt"
    ]
    
    # Check if targets directory exists and has at least one Python file
    targets_dir = Path("targets")
    if not targets_dir.exists():
        print("❌ Missing targets directory")
        return False
    
    target_files = list(targets_dir.glob("*.py"))
    if not target_files:
        print("❌ No target files found in targets/ directory")
        return False
    
    for file_path in required_files:
        if not os.path.exists(file_path):
            print(f"❌ Missing required file: {file_path}")
            return False
    
    # Check for .env file
    if not os.path.exists(".env"):
        print("⚠️  No .env file found. Please create one with your API keys:")
        print("   LLM_PROVIDER=groq")
        print("   GROQ_API_KEY=your-groq-api-key-here")
        print("   OPENAI_API_KEY=your-openai-api-key-here")
        return False
    
    print("✅ Environment setup complete")
    return True


def check_existing_tests(target_function_name: str) -> List[str]:
    """Check if there are existing test files for the target function"""
    tests_dir = Path("tests")
    if not tests_dir.exists():
        return []
    
    # Look for test files that might be related to the target function
    existing_tests = []
    for test_file in tests_dir.glob("*.py"):
        if test_file.name != "__init__.py":
            # Check if the test file imports or tests the target function
            try:
                with open(test_file, 'r') as f:
                    content = f.read()
                    if target_function_name in content:
                        existing_tests.append(str(test_file))
            except:
                pass
    
    return existing_tests


def run_existing_tests(test_files: List[str], target_function_name: str):
    """Run existing test files for the target function"""
    print(f"\n🧪 Running Existing Tests for {target_function_name}")
    print("=" * 50)
    
    if not test_files:
        print("❌ No existing test files found for this target function.")
        return
    
    print(f"📁 Found {len(test_files)} existing test file(s):")
    for test_file in test_files:
        print(f"  - {test_file}")
    
    # Ask user if they want to run existing tests
    run_existing = input(f"\n▶️ Do you want to run the existing test cases for {target_function_name}? (y/n): ").strip().lower()
    
    if run_existing == 'y':
        from pipeline.executor import TestExecutor
        executor = TestExecutor(verbose=True)
        
        print("\n▶️ Executing existing test files...")
        results = executor.run_multiple_tests(test_files)
        
        # Show results
        for result in results:
            print(f"\nTest File: {result['test_file']}")
            print(f"Passed: {result['passed']}")
            print(f"Return Code: {result['return_code']}")
            if result['stdout']:
                print("\n📤 STDOUT:")
                print(result['stdout'])
            if result['stderr']:
                print("\n📤 STDERR:")
                print(result['stderr'])
        
        # Ask if user wants to analyze results
        analyze_input = input("\n🔍 Do you want to analyze the execution results? (y/n): ").strip().lower()
        if analyze_input == 'y':
            from pipeline.analyzer import explain_test_results_with_llm
            print("\n🤖 LLM Explanation of Test Results:")
            llm_explanation = explain_test_results_with_llm(results)
            print(llm_explanation)
    else:
        print("❌ Skipping existing test execution.")


def run_interactive_mode():
    """Run the tool in interactive mode"""
    print("\n🎯 LLMFuzzTestGen - Interactive Mode")
    print("=" * 50)
    
    print("\n📁 Available target functions:")
    targets_dir = Path("targets")
    target_files = list(targets_dir.glob("*.py"))
    
    for i, target_file in enumerate(target_files, 1):
        print(f"  {i}. {target_file.name}")
    
    # Get user choice
    try:
        choice = int(input(f"\nSelect target function (1-{len(target_files)}): ")) - 1
        if 0 <= choice < len(target_files):
            target_path = str(target_files[choice])
        else:
            print("❌ Invalid choice, using default: targets/inc.py")
            target_path = "targets/inc.py"
    except ValueError:
        print("❌ Invalid input, using default: targets/inc.py")
        target_path = "targets/inc.py"
    
    # Extract target function name
    target_function_name = Path(target_path).stem
    
    # Show function code
    function_code = read_code(target_path)
    print(f"\n📄 Function under test ({target_path}):")
    print("-" * 40)
    print(function_code)
    print("-" * 40)
    
    # Check for existing tests
    existing_tests = check_existing_tests(target_function_name)
    
    # Show options based on whether existing tests are found
    if existing_tests:
        print(f"\n🔧 Test Options for {target_function_name}:")
        print("1. Run existing test cases only")
        print("2. Generate new test cases only")
        print("3. Run existing tests first, then generate new ones")
        print("4. Generate new test cases first, then run existing ones")
        
        try:
            option = int(input("Select option (1-4): "))
            if option == 1:
                # Run existing tests only
                run_existing_tests(existing_tests, target_function_name)
                return
            elif option == 2:
                # Generate new tests only
                iterations, category = get_test_iterations()
                run_generation_pipeline(target_path, iterations, category)
            elif option == 3:
                # Run existing first, then generate new
                run_existing_tests(existing_tests, target_function_name)
                print("\n" + "="*50)
                iterations, category = get_test_iterations()
                run_generation_pipeline(target_path, iterations, category)
            elif option == 4:
                # Generate new first, then run existing
                iterations, category = get_test_iterations()
                run_generation_pipeline(target_path, iterations, category)
                print("\n" + "="*50)
                run_existing_tests(existing_tests, target_function_name)
            else:
                print("❌ Invalid option, using option 2 (generate new tests only)")
                iterations, category = get_test_iterations()
                run_generation_pipeline(target_path, iterations, category)
        except ValueError:
            print("❌ Invalid input, using option 2 (generate new tests only)")
            iterations, category = get_test_iterations()
            run_generation_pipeline(target_path, iterations, category)
    else:
        # No existing tests found, proceed with generation only
        print(f"\n🔧 No existing test cases found for {target_function_name}.")
        iterations, category = get_test_iterations()
        run_generation_pipeline(target_path, iterations, category)


def get_test_iterations() -> tuple:
    """Get user choice for test generation iterations and category"""
    print("\n🔧 Test Generation Options:")
    print("1. Quick test (2 iterations) - Basic functionality only")
    print("2. Comprehensive test (5 iterations) - Full coverage with edge cases")
    print("3. Security-focused test (3 iterations) - Security vulnerabilities only")
    
    try:
        option = int(input("Select option (1-3): "))
        if option == 1:
            return 2, "quick"
        elif option == 2:
            return 5, "comprehensive"
        elif option == 3:
            return 3, "security"
        else:
            print("❌ Invalid option, using quick test (2 iterations)")
            return 2, "quick"
    except ValueError:
        print("❌ Invalid input, using quick test (2 iterations)")
        return 2, "quick"


def run_generation_pipeline(target_path: str, iterations: int, category: str = "quick"):
    """Run the test generation pipeline with category-specific generation"""
    print(f"\n🚀 Starting test generation with {iterations} iterations...")
    print(f"🎯 Category: {category.title()}")
    orchestrator = TestPipelineOrchestrator(target_path, "tests")
    orchestrator.run_pipeline(iterations, category)


def run_batch_mode(target_path: str, output_dir: str = "tests", iterations: int = 2):
    """Run the tool in batch mode"""
    print(f"🚀 LLMFuzzTestGen - Batch Mode")
    print(f"📁 Target: {target_path}")
    print(f"📁 Output: {output_dir}")
    print(f"🔄 Iterations: {iterations}")
    
    orchestrator = TestPipelineOrchestrator(target_path, output_dir)
    orchestrator.run_pipeline(iterations)


def validate_generated_tests(test_dir: str = "tests"):
    """Validate all generated test files"""
    print(f"\n🔍 Validating generated tests in {test_dir}...")
    
    test_files = list(Path(test_dir).glob("*.py"))
    
    if not test_files:
        print("❌ No test files found")
        return
    
    total_files = len(test_files)
    valid_files = 0
    
    for test_file in test_files:
        try:
            with open(test_file, 'r') as f:
                test_code = f.read()
            
            validation = validate_test_structure(test_code)
            
            if validation["is_valid_syntax"] and validation["has_assertion"]:
                print(f"✅ {test_file.name}")
                valid_files += 1
            else:
                print(f"❌ {test_file.name} - Issues: {', '.join(validation['issues'])}")
                
        except Exception as e:
            print(f"❌ {test_file.name} - Error: {e}")
    
    print(f"\n📊 Validation Summary:")
    print(f"  Total files: {total_files}")
    print(f"  Valid files: {valid_files}")
    print(f"  Success rate: {(valid_files/total_files)*100:.1f}%")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="LLMFuzzTestGen - LLM-powered Python test generator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main_improved.py                    # Interactive mode
  python main_improved.py --target targets/inc.py --iterations 3
  python main_improved.py --validate         # Validate existing tests
        """
    )
    
    parser.add_argument(
        "--target", 
        type=str, 
        help="Path to target function file"
    )
    parser.add_argument(
        "--output", 
        type=str, 
        default="tests",
        help="Output directory for generated tests"
    )
    parser.add_argument(
        "--iterations", 
        type=int, 
        default=2,
        help="Number of feedback loop iterations"
    )
    parser.add_argument(
        "--validate", 
        action="store_true",
        help="Validate existing generated tests"
    )
    parser.add_argument(
        "--setup", 
        action="store_true",
        help="Setup environment and check dependencies"
    )
    
    args = parser.parse_args()
    
    # Setup mode
    if args.setup:
        setup_environment()
        return
    
    # Validate mode
    if args.validate:
        validate_generated_tests(args.output)
        return
    
    # Check environment
    if not setup_environment():
        print("❌ Environment setup failed. Please fix the issues above.")
        return
    
    # Run appropriate mode
    if args.target:
        # Batch mode
        if not os.path.exists(args.target):
            print(f"❌ Target file not found: {args.target}")
            return
        
        run_batch_mode(args.target, args.output, args.iterations)
    else:
        # Interactive mode
        run_interactive_mode()
    
    # Always validate at the end
    validate_generated_tests(args.output)


if __name__ == "__main__":
    main() 