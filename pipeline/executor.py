"""
Test Executor
Handles running pytest and capturing results with configurable options
"""

import subprocess
import json
import os
import sys
from typing import List, Dict, Any, Optional
from pathlib import Path


class TestExecutor:
    def __init__(self, 
                 timeout: int = 60,
                 max_failures: int = 5,
                 verbose: bool = True,
                 capture_output: bool = True):
        self.timeout = timeout
        self.max_failures = max_failures
        self.verbose = verbose
        self.capture_output = capture_output
    
    def run_single_test(self, test_file: str) -> Dict[str, Any]:
        """
        Run a single test file
        
        Args:
            test_file: Path to test file
            
        Returns:
            Dictionary with test results
        """
        print(f"▶️ Running test: {test_file}")
        
        cmd = [
            sys.executable, "-m", "pytest", 
            test_file,
            "--tb=short",
            f"--maxfail={self.max_failures}"
        ]
        
        if self.verbose:
            cmd.append("-v")
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=self.capture_output,
                text=True,
                timeout=self.timeout
            )
            
            return {
                "test_file": test_file,
                "return_code": result.returncode,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "passed": result.returncode == 0,
                "timeout": False
            }
            
        except subprocess.TimeoutExpired:
            return {
                "test_file": test_file,
                "return_code": -1,
                "stdout": "",
                "stderr": f"Test timed out after {self.timeout} seconds",
                "passed": False,
                "timeout": True
            }
        except Exception as e:
            return {
                "test_file": test_file,
                "return_code": -1,
                "stdout": "",
                "stderr": str(e),
                "passed": False,
                "timeout": False
            }
    
    def run_multiple_tests(self, test_files: List[str]) -> List[Dict[str, Any]]:
        """
        Run multiple test files
        
        Args:
            test_files: List of test file paths
            
        Returns:
            List of test results
        """
        results = []
        for test_file in test_files:
            result = self.run_single_test(test_file)
            results.append(result)
        return results
    
    def run_tests_with_coverage(self, test_files: List[str], coverage_target: str = "targets") -> Dict[str, Any]:
        """
        Run tests with coverage analysis
        
        Args:
            test_files: List of test file paths
            coverage_target: Target directory for coverage analysis
            
        Returns:
            Dictionary with coverage and test results
        """
        try:
            cmd = [
                sys.executable, "-m", "pytest",
                *test_files,
                f"--cov={coverage_target}",
                "--cov-report=json",
                "--tb=short"
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=self.timeout)
            
            # Parse coverage from output
            coverage_info = self._parse_coverage_output(result.stdout)
            
            return {
                "coverage": coverage_info,
                "test_results": result.returncode == 0,
                "output": result.stdout,
                "error": result.stderr
            }
            
        except Exception as e:
            return {
                "coverage": {"percentage": 0.0},
                "test_results": False,
                "output": "",
                "error": str(e)
            }
    
    def _parse_coverage_output(self, output: str) -> Dict[str, Any]:
        """Parse coverage information from pytest output"""
        coverage_info = {
            "percentage": 0.0,
            "lines_covered": 0,
            "lines_total": 0
        }
        
        for line in output.split('\n'):
            if "TOTAL" in line and "%" in line:
                try:
                    # Extract percentage from output like "TOTAL 100%"
                    parts = line.split()
                    for part in parts:
                        if "%" in part:
                            coverage_info["percentage"] = float(part.replace('%', ''))
                            break
                except:
                    pass
        
        return coverage_info


def run_pytest(test_path: str = "tests/", max_failures: int = 5) -> List[Dict[str, Any]]:
    """
    Legacy function for backward compatibility
    """
    executor = TestExecutor(max_failures=max_failures)
    
    if os.path.isfile(test_path):
        return [executor.run_single_test(test_path)]
    else:
        # Run all test files in directory
        test_files = list(Path(test_path).glob("*.py"))
        return executor.run_multiple_tests([str(f) for f in test_files])


def run_single_test(test_file: str, test_function: str = None) -> Dict[str, Any]:
    """
    Legacy function for backward compatibility
    """
    executor = TestExecutor()
    
    if test_function:
        test_path = f"{test_file}::{test_function}"
    else:
        test_path = test_file
    
    return executor.run_single_test(test_path)


def get_test_coverage(test_path: str = "tests/") -> Dict[str, Any]:
    """
    Legacy function for backward compatibility
    """
    executor = TestExecutor()
    
    if os.path.isfile(test_path):
        test_files = [test_path]
    else:
        test_files = [str(f) for f in Path(test_path).glob("*.py")]
    
    return executor.run_tests_with_coverage(test_files)


if __name__ == "__main__":
    # Test the executor
    executor = TestExecutor(verbose=True)
    
    # Test with a sample test file
    test_file = "tests/test_import_fix.py"
    if os.path.exists(test_file):
        result = executor.run_single_test(test_file)
        print("Test Result:", result)
    else:
        print(f"Test file {test_file} not found") 