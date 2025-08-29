"""
Test to verify import issues are resolved
"""

import sys
import os

# Add the project root to the path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_import_targets():
    """Test that we can import from targets module"""
    try:
        from targets.inc import inc, dec
        assert inc(1) == 2
        assert dec(2) == 1
        print("✅ Import test passed")
        return True
    except ImportError as e:
        print(f"❌ Import test failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Function test failed: {e}")
        return False

def test_import_agents():
    """Test that we can import from agents module"""
    try:
        from agents.input_value_generator import get_input_value
        from agents.test_case_generator import generate_test_case
        from agents.formatter import format_test_code
        print("✅ Agents import test passed")
        return True
    except ImportError as e:
        print(f"❌ Agents import test failed: {e}")
        return False

def test_import_pipeline():
    """Test that we can import from pipeline module"""
    try:
        from pipeline.orchestrator import TestPipelineOrchestrator
        from pipeline.executor import run_pytest
        from pipeline.analyzer import extract_failures
        print("✅ Pipeline import test passed")
        return True
    except ImportError as e:
        print(f"❌ Pipeline import test failed: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Running import tests...")
    
    tests = [
        test_import_targets,
        test_import_agents,
        test_import_pipeline
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print(f"\n📊 Import Test Results: {passed}/{total} passed")
    
    if passed == total:
        print("✅ All import tests passed!")
    else:
        print("❌ Some import tests failed. Check your setup.") 