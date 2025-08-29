# LLMFuzzTestGen 🧪

A modular, command-line tool that automates Python unit test generation using Large Language Models (LLMs), with iterative improvement through adaptive feedback loops. The system emphasizes both passing and failing test cases to enable semantic fuzzing, detect hidden edge cases, and expose behavioral vulnerabilities.

## 🎯 Features

- **🤖 LLM-Powered Test Generation**: Uses LLaMA 3.3 70B or other LLMs to generate comprehensive test cases
- **🔄 Adaptive Feedback Loop**: Iteratively improves tests based on execution results
- **🔍 Semantic Fuzzing**: Generates both positive and negative test cases to expose edge cases
- **🛡️ Security Testing**: Focuses on detecting type coercion vulnerabilities and boundary violations
- **📊 Test Analysis**: Provides detailed feedback and failure categorization
- **🎛️ Modular Architecture**: Easy to extend and customize for different testing scenarios

## 🏗️ Architecture

```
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
└── README.md                   # This file
```

## 🚀 Quick Start

### 1. Installation

```bash
# Clone the repository
git clone <repository-url>
cd LLMFuzzTestGen

# Install dependencies
pip install -r requirements.txt

# Create .env file with your API keys
echo "LLM_PROVIDER=groq" > .env
echo "GROQ_API_KEY=your-groq-api-key-here" >> .env
echo "OPENAI_API_KEY=your-openai-api-key-here" >> .env
```

### 2. Basic Usage

```bash
# Interactive mode (recommended for first-time users)
python main_improved.py

# Batch mode with specific target
python main_improved.py --target targets/inc.py --iterations 3

# Validate existing tests
python main_improved.py --validate

# Setup environment check
python main_improved.py --setup
```

### 3. Example Workflow

1. **Place your function** in the `targets/` directory
2. **Run the tool** in interactive mode
3. **Select your target function** from the list
4. **Choose test options** (quick, comprehensive, or security-focused)
5. **Review generated tests** in the `tests/` directory
6. **Run tests manually** or use the validation feature

## 🔧 Configuration

### Environment Variables (.env)

```env
LLM_PROVIDER=groq                    # LLM provider (groq, openai, anthropic)
GROQ_API_KEY=your-groq-api-key       # Groq API key
OPENAI_API_KEY=your-openai-api-key   # OpenAI API key (backup)
MODEL_NAME=llama-3.3-70b-versatile   # Model to use
```

### Target Functions

Place your functions to test in the `targets/` directory:

```python
# targets/my_function.py
def my_function(x):
    """Your function under test"""
    return x + 1
```

## 🧠 How It Works

### 1. Input Generation
The system generates diverse test inputs:
- **Positive cases**: Values that should make tests pass
- **Negative cases**: Values that should make tests fail
- **Edge cases**: Boundary values and unusual inputs
- **Security cases**: Values that might expose vulnerabilities

### 2. Test Generation
LLM generates pytest-compatible test cases:
```python
def test_my_function_positive():
    assert my_function(4) == 5

def test_my_function_negative():
    assert my_function("string") == "string1"
```

### 3. Execution & Analysis
- Runs generated tests using pytest
- Captures failures and errors
- Categorizes issues (assertion errors, type errors, etc.)

### 4. Feedback Loop
- Uses failure information to generate better inputs
- Creates improved test cases based on past errors
- Iteratively refines the testing approach

## 📊 Test Types

### Positive Tests
- Verify expected behavior
- Use valid inputs
- Should pass when function works correctly

### Negative Tests
- Test error handling
- Use invalid or edge case inputs
- Should fail appropriately or handle errors gracefully

### Security Tests
- Focus on type coercion vulnerabilities
- Test boundary conditions
- Look for potential security issues

### Edge Case Tests
- Test boundary values
- Use unusual but valid inputs
- Verify robust error handling

## 🔍 Output Examples

### Generated Test File
```python
import pytest
from targets.inc import inc

def test_inc_positive():
    """Test normal increment functionality"""
    assert inc(4) == 5

def test_inc_negative_input():
    """Test behavior with negative numbers"""
    assert inc(-1) == 0

def test_inc_edge_case():
    """Test edge case with zero"""
    assert inc(0) == 1

def test_inc_type_error():
    """Test type error handling"""
    with pytest.raises(TypeError):
        inc("string")
```

### Analysis Output
```
📊 Test Results:
  ✅ PASS: test_inc_positive
  ✅ PASS: test_inc_negative_input
  ❌ FAIL: test_inc_type_error - TypeError: unsupported operand type(s) for +: 'str' and 'int'
  ✅ PASS: test_inc_edge_case

🔄 Applying feedback loop...
📝 Found 1 test failure, generating improved inputs...
✅ Generated improved test: tests/test_0_improved.py
```

## 🛠️ Advanced Usage

### Custom Test Types
Add new test types in `agents/input_value_generator.py`:

```python
def get_input_value(function_code, test_code, test_type="positive"):
    # Add your custom test type logic here
    if test_type == "performance":
        # Generate inputs for performance testing
        pass
```

### Custom Analyzers
Extend `pipeline/analyzer.py` for custom failure analysis:

```python
def custom_failure_analyzer(failures):
    """Your custom failure analysis logic"""
    # Analyze failures for specific patterns
    pass
```

### Integration with CI/CD
Add to your GitHub Actions workflow:

```yaml
- name: Generate Tests
  run: |
    python main_improved.py --target src/my_module.py --iterations 2
    python -m pytest tests/ --cov=src/
```

## 🔧 Troubleshooting

### Common Issues

1. **Import errors**: Ensure target functions are properly importable
2. **API key issues**: Check your `.env` file and API key validity
3. **Test failures**: Review generated tests and adjust input generation
4. **Timeout errors**: Increase timeout in `pipeline/executor.py`

### Debug Mode
Enable verbose output by modifying the orchestrator:

```python
# In pipeline/orchestrator.py
print(f"🔍 Debug: Generated input: {input_value}")
print(f"🔍 Debug: Generated test: {test_code}")
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add your improvements
4. Test thoroughly
5. Submit a pull request

### Development Setup

```bash
# Install development dependencies
pip install -r requirements.txt
pip install pytest-cov black flake8

# Run tests
python -m pytest tests/

# Format code
black .

# Lint code
flake8 .
```

## 📈 Future Enhancements

- [ ] Web-based GUI for drag-and-drop testing
- [ ] PyPI packaging for easy installation
- [ ] Multi-language support (Java, TypeScript, etc.)
- [ ] Integration with mutation testing tools
- [ ] Advanced security vulnerability detection
- [ ] Machine learning-based test optimization

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Built with [LangChain](https://langchain.com/) for LLM orchestration
- Powered by [Groq](https://groq.com/) and [OpenAI](https://openai.com/) APIs
- Test execution with [pytest](https://pytest.org/)

---

**Happy Testing! 🧪✨** # TestGenerator2SecurityFuzzv1
