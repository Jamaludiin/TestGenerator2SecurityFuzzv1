#!/usr/bin/env python3
"""
Demo script to test category-specific test generation
"""

import os
import sys
from pathlib import Path

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.test_case_generator import generate_test_case_with_feedback, _get_category_config
from utils.file_utils import read_code

def test_category_configs():
    """Test the category configuration system"""
    print("🔧 Testing Category Configurations")
    print("=" * 50)
    
    categories = ["quick", "comprehensive", "security"]
    
    for category in categories:
        config = _get_category_config(category)
        print(f"\n📋 {category.upper()} Category:")
        print(f"   Focus: {config['focus']}")
        print(f"   Complexity: {config['complexity']}")
        print(f"   Test Count: {config['test_count']}")
        print(f"   Include Edge Cases: {config['include_edge_cases']}")
        print(f"   Include Security: {config['include_security']}")

def test_category_generation():
    """Test category-specific test generation"""
    print("\n🧪 Testing Category-Specific Generation")
    print("=" * 50)
    
    # Read a sample target
    target_path = "targets/Calculator.py"
    if not os.path.exists(target_path):
        print(f"❌ Target file not found: {target_path}")
        return
    
    target_code = read_code(target_path)
    target_name = Path(target_path).stem
    
    categories = ["quick", "comprehensive", "security"]
    test_types = ["positive", "negative"]
    
    for category in categories:
        print(f"\n🎯 {category.upper()} Category Tests:")
        print("-" * 30)
        
        for test_type in test_types:
            try:
                print(f"\n📝 Generating {test_type} test for {category} category...")
                test_code = generate_test_case_with_feedback(
                    target_code, 
                    test_type, 
                    target_name, 
                    feedback_data=[], 
                    category=category
                )
                
                # Save the generated test
                output_file = f"test_{category}_{test_type}_demo.py"
                with open(output_file, "w") as f:
                    f.write(test_code)
                
                print(f"✅ Generated: {output_file}")
                print(f"📏 Code length: {len(test_code)} characters")
                
                # Show a preview
                lines = test_code.split('\n')
                print("📄 Preview (first 5 lines):")
                for i, line in enumerate(lines[:5]):
                    print(f"   {i+1}: {line}")
                if len(lines) > 5:
                    print(f"   ... ({len(lines) - 5} more lines)")
                
            except Exception as e:
                print(f"❌ Error generating {test_type} test for {category}: {e}")

def main():
    """Main demo function"""
    print("🚀 LLMFuzzTestGen - Category-Specific Test Generation Demo")
    print("=" * 60)
    
    # Test category configurations
    test_category_configs()
    
    # Test category generation
    test_category_generation()
    
    print("\n✅ Demo complete!")
    print("📁 Check the generated test files to see the differences between categories.")

if __name__ == "__main__":
    main()
