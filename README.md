# LLMFuzzTestGen

An LLM-powered Python unit test generator with feedback-driven approach using Groq API.

## Project Structure

```
FomalTesterFASIHA/
├── main.py                 # Main entry point
├── requirements.txt        # Dependencies
├── .env                    # API keys (GROQ_API_KEY)
├── agents/                 # Intelligent agents
│   ├── __init__.py
│   ├── test_case_generator.py   # Generates test cases using LLM
│   ├── input_value_generator.py # Generates input values
│   ├── formatter.py             # Formats & validates test code
│   ├── test_analyzer.py         # Analyzes test results
│   └── test_runner.py           # Executes tests with pytest
├── pipeline/               # Orchestration layer
│   ├── __init__.py
│   ├── orchestrator.py     # Main pipeline coordinator
│   ├── analyzer.py         # Test output analyzer
│   └── executor.py         # Test executor
├── utils/                  # Utility functions
│   ├── __init__.py
│   └── file_utils.py       # File operations
├── targets/                # Target code to test
│   ├── Calculator.py
│   ├── ATMSimulation.py
│   └── StudentGradingSystem.py
├── tests/                  # Generated test files (created at runtime)
└── dump/                   # Archived/old files
```

## Quick Start

### 1. Setup Environment

```bash
cd FomalTesterFASIHA

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure API Key

Edit `.env` file:
```
GROQ_API_KEY=your-groq-api-key-here
```

### 3. Run the Tool

**Interactive Mode (recommended):**
```bash
python main.py
```

**Batch Mode:**
```bash
# Test a specific target file
python main.py --target targets/Calculator.py --iterations 3

# Test with custom output directory
python main.py --target targets/ATMSimulation.py --output my_tests --iterations 2
```

**Validate Generated Tests:**
```bash
python main.py --validate
```

## How It Works

```
┌─────────────────┐
│   Target Code   │  (targets/*.py)
└────────┬────────┘
         ▼
┌─────────────────┐
│ Test Generator  │  Generates test cases using LLM
│    Agent        │
└────────┬────────┘
         ▼
┌─────────────────┐
│   Formatter     │  Validates & formats test code
│    Agent        │
└────────┬────────┘
         ▼
┌─────────────────┐
│  Test Runner    │  Executes tests with pytest
│    Agent        │
└────────┬────────┘
         ▼
┌─────────────────────────────────────────────┐
│         FEEDBACK ANALYZER AGENT             │
│  ┌─────────────────────────────────────┐    │
│  │ 1. Collect all test failures        │    │
│  │ 2. Categorize by error type         │    │
│  │ 3. PRIORITIZE by severity           │    │
│  │    🔴 CRITICAL → 🟠 HIGH → 🟡 MED   │    │
│  │ 4. Generate actionable suggestions  │    │
│  │ 5. LLM analysis for root cause      │    │
│  └─────────────────────────────────────┘    │
└────────┬────────────────────────────────────┘
         ▼
┌─────────────────┐
│   Prioritized   │ ──────────► Next iteration
│    Feedback     │   (CRITICAL issues first)
└─────────────────┘
```

## Agents Overview

| Agent | File | Purpose |
|-------|------|---------|
| **Test Case Generator** | `test_case_generator.py` | Uses LLM to generate diverse test cases (positive, negative, edge cases, security) |
| **Input Value Generator** | `input_value_generator.py` | Generates appropriate input values for tests |
| **Formatter** | `formatter.py` | Formats, validates, and fixes test code syntax |
| **Test Analyzer** | `test_analyzer.py` | Basic analysis of execution results |
| **Test Runner** | `test_runner.py` | Executes tests using pytest |
| **Feedback Analyzer** | `feedback_analyzer.py` | **Core feedback-driven agent** - Analyzes failures, prioritizes by severity, generates actionable suggestions for next iteration |

### Feedback Analyzer (Key Agent)

The `feedback_analyzer.py` is the core of the feedback-driven approach:

```
Test Execution → Collect Results → Categorize Errors → PRIORITIZE by Severity → Generate Suggestions → Next Iteration
```

**Priority Levels:**
- 🔴 **CRITICAL**: Syntax/Import errors (blocks execution)
- 🟠 **HIGH**: Type/Attribute errors (major issues)
- 🟡 **MEDIUM**: Assertion/Value errors (logic issues)
- 🟢 **LOW**: Unknown/minor issues

**Error Categories:**
- `syntax_error`, `import_error`, `type_error`, `assertion_error`
- `attribute_error`, `value_error`, `runtime_error`, `security_issue`

## Test Categories

- **Quick Test** (2 iterations): Basic functionality tests
- **Comprehensive Test** (5 iterations): Full coverage with edge cases
- **Security Test** (3 iterations): Security vulnerability focused

## Adding New Targets

1. Create a new Python file in `targets/` directory
2. Run `python main.py` and select your new target

## Example

```bash
$ python main.py

🔧 Setting up LLMFuzzTestGen environment...
✅ Environment setup complete

🎯 LLMFuzzTestGen - Interactive Mode
==================================================

📁 Available target functions:
  1. Calculator.py
  2. ATMSimulation.py
  3. StudentGradingSystem.py

Select target function (1-3): 1

📄 Function under test (targets/Calculator.py):
----------------------------------------
class Calculator:
    def add(self, a, b):
        return a + b
    ...
----------------------------------------

🔧 Test Generation Options:
1. Quick test (2 iterations) - Basic functionality only
2. Comprehensive test (5 iterations) - Full coverage
3. Security-focused test (3 iterations) - Security only

Select option (1-3): 1

🚀 Starting test generation with 2 iterations...
```

## Requirements

- Python 3.8+
- Groq API key
- Dependencies: `langchain-groq`, `langchain-core`, `python-dotenv`, `pytest`
# TetsCaseGenratorV4
