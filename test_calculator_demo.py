#!/usr/bin/env python3
"""
Demo script to test Calculator test generation
"""

import os
import sys
from pathlib import Path

# Add the project root to the path
sys.path.append(str(Path(__file__).parent))

from agents.test_case_generator import generate_test_case, analyze_target_code

def test_calculator_generation():
    """Test Calculator test generation"""
    
    # Read the Calculator target
    calculator_path = Path("targets/Calculator.py")
    if not calculator_path.exists():
        print("❌ Calculator.py not found")
        return
    
    with open(calculator_path, 'r') as f:
        calculator_code = f.read()
    
    print("📄 Calculator Code:")
    print("=" * 50)
    print(calculator_code)
    print("=" * 50)
    
    # Analyze the code
    analysis = analyze_target_code(calculator_code)
    print(f"\n🔍 Code Analysis:")
    print(f"- Has Classes: {analysis['has_classes']}")
    print(f"- Has Functions: {analysis['has_functions']}")
    if analysis['classes']:
        class_info = analysis['classes'][0]
        print(f"- Class Name: {class_info['name']}")
        print(f"- Methods: {[m['name'] for m in class_info['methods']]}")
    
    # Generate different types of tests
    test_types = ["positive", "negative", "edge_case", "security"]
    
    for test_type in test_types:
        print(f"\n🧪 Generating {test_type} tests...")
        test_code = generate_test_case(calculator_code, test_type, "Calculator")
        
        print(f"✅ Generated {test_type} test:")
        print("-" * 30)
        print(test_code)
        print("-" * 30)
        
        # Save to file
        test_file = f"tests/test_calculator_{test_type}_demo.py"
        os.makedirs("tests", exist_ok=True)
        with open(test_file, 'w') as f:
            f.write(test_code)
        print(f"💾 Saved to: {test_file}")

if __name__ == "__main__":
    test_calculator_generation() 