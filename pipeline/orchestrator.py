"""
Pipeline Orchestrator
Coordinates the entire LLM-based test generation and feedback loop
"""

import os
import sys
from typing import List, Dict, Any
from pathlib import Path
import subprocess

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.input_value_generator import get_input_value, get_feedback_aware_input
from agents.test_case_generator import generate_test_case, generate_test_case_with_feedback, generate_fuzzing_test_suite
from agents.formatter import format_test_code
from pipeline.analyzer import analyze_test_output, generate_failure_summary, explain_test_results_with_llm
from pipeline.executor import TestExecutor
from utils.file_utils import read_code, append_to_file


class TestPipelineOrchestrator:
    def __init__(self, target_function_path: str, test_output_dir: str = "tests"):
        self.target_function_path = target_function_path
        self.test_output_dir = test_output_dir
        self.function_code = read_code(target_function_path)
        self.target_name = Path(target_function_path).stem  # Extract target name (e.g., "ATMSimulation")
        self.feedback_loop_count = 0
        self.max_feedback_loops = 3
        
        # Ensure test directory exists
        Path(test_output_dir).mkdir(exist_ok=True)
    
    def run_pipeline(self, num_iterations: int = 2, category: str = "quick"):
        """Run the complete test generation pipeline with feedback loops and category-specific generation"""
        print("🚀 Starting LLMFuzzTestGen Pipeline...")
        print(f"📁 Target function: {self.target_function_path}")
        print(f"📁 Target name: {self.target_name}")
        print(f"📁 Test output directory: {self.test_output_dir}")
        print(f"🎯 Category: {category.title()}")
        
        all_test_files = []
        feedback_data = []  # Store feedback from previous iterations
        
        for iteration in range(num_iterations):
            print(f"\n🔄 Iteration {iteration + 1}/{num_iterations}")
            
            # Generate test cases with feedback from previous iterations and category-specific logic
            test_files = self._generate_test_cases_with_feedback(iteration, feedback_data, category)
            all_test_files.extend(test_files)
            
            # Execute tests and collect feedback
            if iteration < num_iterations - 1:  # Don't execute on last iteration
                feedback_data = self._execute_and_analyze_tests(test_files)
        
        print("\n✅ Test generation complete!")
        print(f"📁 Check the '{self.test_output_dir}/' directory for generated test files")
        
        # Prompt user to execute tests
        user_input = input("\n▶️ Do you want to execute the generated test cases now? (y/n): ").strip().lower()
        if user_input == 'y':
            exec_mode = self._prompt_execution_mode()
            exec_results = self._run_tests_with_mode(all_test_files, exec_mode)
            analyze_input = input("\n🔍 Do you want to analyze the execution results now? (y/n): ").strip().lower()
            if analyze_input == 'y':
                self._analyze_execution_results(exec_results)
            else:
                print("❌ Analysis skipped. You can analyze results later.")
        else:
            print("❌ Test execution skipped. You can run the tests later.")

    def _generate_test_cases_with_feedback(self, iteration: int, feedback_data: list, category: str = "quick") -> List[str]:
        """Generate test cases with feedback from previous iterations and category-specific logic"""
        print("🧪 Generating diverse fuzzing test cases...")
        
        # Get category-specific test types and configuration
        test_config = self._get_category_config(category)
        test_types = test_config["test_types"]
        test_files = []
        
        for test_type in test_types:
            try:
                # Generate test case using the actual target code and name with feedback and category
                test_code = generate_test_case_with_feedback(
                    self.function_code,  # Pass the actual target code
                    test_type, 
                    self.target_name,    # Pass the target name
                    feedback_data,       # Pass feedback from previous iterations
                    category            # Pass category for specific generation
                )
                
                # Format and save test
                formatted_code = format_test_code(test_code, self.target_name)
                test_file_path = f"{self.test_output_dir}/test_generated_{iteration}_{test_type}.py"
                
                with open(test_file_path, "w") as f:
                    f.write(formatted_code)
                print(f"✅ Generated {test_type} test: {test_file_path}")
                test_files.append(test_file_path)
                
            except Exception as e:
                print(f"❌ Error generating {test_type} test: {e}")
        
        return test_files

    def _get_category_config(self, category: str) -> dict:
        """Get category-specific configuration for test generation"""
        configs = {
            "quick": {
                "test_types": ["positive", "negative"],
                "focus": "Basic functionality only",
                "complexity": "simple",
                "test_count_per_type": 2
            },
            "comprehensive": {
                "test_types": ["positive", "negative", "edge_case", "security"],
                "focus": "Complete coverage with edge cases",
                "complexity": "high",
                "test_count_per_type": 5
            },
            "security": {
                "test_types": ["security", "negative"],
                "focus": "Security vulnerabilities only",
                "complexity": "medium",
                "test_count_per_type": 3
            }
        }
        
        return configs.get(category, configs["quick"])

    def _execute_and_analyze_tests(self, test_files: List[str]) -> List[Dict]:
        """Execute tests and analyze failures for feedback"""
        print("🔍 Executing tests for feedback analysis...")
        
        feedback_data = []
        executor = TestExecutor(timeout=30, max_failures=10, verbose=False, capture_output=True)
        
        for test_file in test_files:
            try:
                result = executor.run_single_test(test_file)
                
                if not result['passed']:
                    # Analyze the failure
                    failure_analysis = self._analyze_test_failure(result)
                    feedback_data.append({
                        'test_file': test_file,
                        'failure_type': failure_analysis['type'],
                        'error_message': failure_analysis['message'],
                        'suggestions': failure_analysis['suggestions']
                    })
                    
            except Exception as e:
                feedback_data.append({
                    'test_file': test_file,
                    'failure_type': 'execution_error',
                    'error_message': str(e),
                    'suggestions': ['Check file permissions', 'Verify Python environment']
                })
        
        return feedback_data

    def _analyze_test_failure(self, result: Dict) -> Dict:
        """Analyze a test failure and provide suggestions"""
        stderr = result.get('stderr', '')
        stdout = result.get('stdout', '')
        full_output = stderr + stdout
        
        analysis = {
            'type': 'unknown',
            'message': full_output,
            'suggestions': []
        }
        
        # Analyze common failure patterns
        if 'SyntaxError' in full_output:
            analysis['type'] = 'syntax_error'
            analysis['suggestions'] = [
                'Fix indentation issues',
                'Check for missing colons',
                'Verify proper function definitions',
                'Ensure proper import statements'
            ]
        elif 'ImportError' in full_output:
            analysis['type'] = 'import_error'
            analysis['suggestions'] = [
                'Check import statements',
                'Verify target module exists',
                'Ensure correct module path'
            ]
        elif 'AttributeError' in full_output:
            analysis['type'] = 'attribute_error'
            analysis['suggestions'] = [
                'Check method/attribute names',
                'Verify class structure',
                'Ensure proper object instantiation'
            ]
        elif 'AssertionError' in full_output:
            analysis['type'] = 'assertion_error'
            analysis['suggestions'] = [
                'Review test logic',
                'Check expected vs actual values',
                'Verify test assumptions'
            ]
        elif 'TypeError' in full_output:
            analysis['type'] = 'type_error'
            analysis['suggestions'] = [
                'Check parameter types',
                'Verify method signatures',
                'Ensure proper type handling'
            ]
        
        return analysis
    
    def _prompt_execution_mode(self) -> int:
        print("\n🧪 Test Executor Options")
        print("=" * 50)
        print("1. Basic Execution (default)")
        print("   - Timeout: 60 seconds\n   - Max failures: 5\n   - Verbose output")
        print("2. Fast Execution\n   - Timeout: 30 seconds\n   - Max failures: 3\n   - Quick feedback")
        print("3. Comprehensive Execution\n   - Timeout: 120 seconds\n   - Max failures: 10\n   - With coverage analysis")
        print("4. Debug Execution\n   - Timeout: 300 seconds\n   - Max failures: 1\n   - Detailed output")
        try:
            mode = int(input("Select execution mode (1-4): "))
            if mode not in [1,2,3,4]:
                print("❌ Invalid choice, using basic execution")
                mode = 1
        except ValueError:
            print("❌ Invalid input, using basic execution")
            mode = 1
        return mode

    def _run_tests_with_mode(self, test_files: List[str], mode: int) -> List[Dict[str, Any]]:
        if mode == 1:
            executor = TestExecutor(timeout=60, max_failures=5, verbose=True, capture_output=True)
        elif mode == 2:
            executor = TestExecutor(timeout=30, max_failures=3, verbose=False, capture_output=True)
        elif mode == 3:
            executor = TestExecutor(timeout=120, max_failures=10, verbose=True, capture_output=True)
        elif mode == 4:
            executor = TestExecutor(timeout=300, max_failures=1, verbose=True, capture_output=True)
        else:
            executor = TestExecutor(timeout=60, max_failures=5, verbose=True, capture_output=True)
        print("\n▶️ Executing test files...")
        results = executor.run_multiple_tests(test_files)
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
        return results

    def _analyze_execution_results(self, exec_results: List[Dict[str, Any]]):
        print("\n🔍 Analyzing Execution Results...")
        for result in exec_results:
            full_output = (result.get('stdout') or '') + "\n" + (result.get('stderr') or '')
            failures = analyze_test_output(full_output)
            summary = generate_failure_summary(failures)
            print(f"\n📊 Analysis for {result['test_file']}:")
            print(summary)
        # LLM-based explanation
        print("\n🤖 LLM Explanation of Test Results:")
        llm_explanation = explain_test_results_with_llm(exec_results)
        print(llm_explanation)


def run_pipeline(target_function_path: str = None, test_output_dir: str = "tests"):
    """Main entry point for the pipeline"""
    if target_function_path is None:
        # Default to the inc.py function
        target_function_path = os.path.join(
            os.path.dirname(__file__), 
            "..", 
            "targets", 
            "inc.py"
        )
    
    orchestrator = TestPipelineOrchestrator(target_function_path, test_output_dir)
    orchestrator.run_pipeline()


if __name__ == "__main__":
    run_pipeline() 