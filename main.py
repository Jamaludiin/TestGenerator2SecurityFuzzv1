# NOT working AS I WANTED
# 
# main.py
# Pipeline runner


# main.py

# main.py
# Pipeline runner with options

from utils.file_utils import read_code, append_to_file
from agents.test_case_generator import generate_test_case
from agents.input_value_generator import get_input_value
from agents.generate_input_value5 import formated_test_case
from agents.test_runner import run_tests
from agents.test_analyzer import analyze_test_feedback

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))


# === File paths ===
target_function_path = "/Users/LLM and HuggingFace/LangChainTutorialCourse/PyTestAutomate/TestGenerator2Fuzz2/targets/inc.py"
test_file_path = "/Users/LLM and HuggingFace/LangChainTutorialCourse/PyTestAutomate/TestGenerator2Fuzz2/tests/test_inc2.py"
test_file_path2 = "/Users/LLM and HuggingFace/LangChainTutorialCourse/PyTestAutomate/TestGenerator2Fuzz2/tests/test_inc2.py"

# === Show options ===
print("🔧 Select an option:")
print("1. Generate new test cases")
print("2. Run existing tests and analyze feedback")

choice = input("Enter 1 or 2: ").strip()

# === Option 1: Generate Test Cases ===
if choice == "1":
    function_code = read_code(target_function_path)

    temp_test_code = """
from inc import inc
def test_temp():
    assert inc(x) == x + 1
"""

    pass_input = get_input_value(function_code, temp_test_code, "positive")
    fail_input = get_input_value(function_code, temp_test_code, "negative")

    test_positive = generate_test_case(function_code, "positive", pass_input)
    test_negative = generate_test_case(function_code, "negative", fail_input)

    append_to_file(test_file_path, test_positive)
    append_to_file(test_file_path, test_negative)
    print(f"✅ Tests added to {test_file_path}")

    formated_test_case(test_file_path2)
    print(f"✅ Tests also added to {test_file_path2}")

# === Option 2: Run and Analyze ===
elif choice == "2":
    print("\n▶️ Running tests...")
    test_results = run_tests(test_file_path)

    print("\n📊 Analyzing test results...")
    feedback = analyze_test_feedback(test_results)
    print("\n📝 Test Feedback:\n", feedback)

    # 🔁 Feedback-aware input suggestion
    past_errors = "\n".join([
        r.get("stderr", "") or r.get("stdout", "") 
        for r in test_results if "error" in r.get("stderr", "").lower()
    ])

    if past_errors.strip():
        function_code = read_code(target_function_path)
        test_code = read_code(test_file_path)
        
        from agents.input_value_generator import get_feedback_aware_input
        new_input = get_feedback_aware_input(function_code, test_code, past_errors)
        
        print(f"🧪 New input based on past error: {new_input}")


else:
    print("❌ Invalid choice. Please enter 1 or 2.")





"""
from utils.file_utils import read_code, append_to_file
from agents.test_case_generator import generate_test_case
from agents.input_value_generator import get_input_value
from agents.generate_input_value5 import formated_test_case


# === File paths ===
target_function_path = "/Users/LLM and HuggingFace/LangChainTutorialCourse/PyTestAutomate/TestGenerator2Fuzz2/targets/inc.py"
test_file_path = "/Users/LLM and HuggingFace/LangChainTutorialCourse/PyTestAutomate/TestGenerator2Fuzz2/tests/test_inc2.py"

# === Read function code ===
function_code = read_code(target_function_path)

# === Temporary generic test for value generation ===
temp_test_code = """
from targets import inc
def test_temp():
    assert inc(x) == x + 1
"""

# === Generate passing & failing input values ===
pass_input = get_input_value(function_code, temp_test_code, "positive")
fail_input = get_input_value(function_code, temp_test_code, "negative")

# === Generate corresponding tests ===
test_positive = generate_test_case(function_code, "positive", pass_input)
test_negative = generate_test_case(function_code, "negative", fail_input)

# === Save test cases to test file ===
append_to_file(test_file_path, test_positive)
append_to_file(test_file_path, test_negative)

print(f"✅ Tests added to {test_file_path}")

test_file_path2 = "/Users/LLM and HuggingFace/LangChainTutorialCourse/PyTestAutomate/TestGenerator2/tests/test_inc2.py"

formated_test_case(test_file_path2)
print(f"✅ Tests added to {test_file_path2}")
"""