# agents/test_runner.py

import subprocess
import os

def run_tests(test_file_path, iterations=10):
    results = []
    for i in range(iterations):
        print(f"⚙️ Running iteration {i + 1}")
        try:
            result = subprocess.run(
                ["pytest", test_file_path, "-q", "--tb=short"],
                capture_output=True,
                text=True
            )
            results.append({
                "iteration": i + 1,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "returncode": result.returncode
            })
        except Exception as e:
            results.append({
                "iteration": i + 1,
                "error": str(e)
            })
    return results
