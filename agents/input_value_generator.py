# input_value_generator.py
# Generates passing/failing values


"""--

### 🧠 Agent 2: Input Value Generator (`input_value_generator.py`)
Generates the `input` that will make the test **pass** or **fail**.
"""
# agents/input_value_generator.py

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.output_parsers import JsonOutputParser
import os
import re
import json
from dotenv import load_dotenv

load_dotenv()
groq_api_key = os.getenv('GROQ_API_KEY')
llm = ChatGroq(
    model="qwen/qwen3-32b", # llama-3.1-8b-instant, llama-3.1-70b-versatile, qwen/qwen3-32b
    temperature=0.7,
    max_tokens=32767,
    timeout=10,
    max_retries=2,
)

def extract_json_from_mixed_output(response_text):
    """Extract JSON from mixed output (code + JSON)"""
    # Look for JSON pattern in the response
    json_pattern = r'\{[^{}]*"input"[^{}]*\}'
    matches = re.findall(json_pattern, response_text)
    
    if matches:
        try:
            # Try to parse the first JSON match
            return json.loads(matches[0])
        except json.JSONDecodeError:
            pass
    
    # If no JSON found, try to extract a simple value
    # Look for patterns like {"input": 4} or {"input": "value"}
    simple_pattern = r'\{[^{}]*"input"[^{}]*:?\s*([^,}]+)[^{}]*\}'
    matches = re.findall(simple_pattern, response_text)
    
    if matches:
        value = matches[0].strip().strip('"')
        try:
            # Try to convert to int if it's a number
            return {"input": int(value)}
        except ValueError:
            return {"input": value}
    
    # Fallback: return a default value
    return {"input": 4}


"""
🧠 When to Use
Use get_input_value() for basic deterministic test case generation.

Use get_feedback_aware_input() when you have error logs from failed test cases and want to guide the LLM to generate more meaningful "fuzzy" inputs to further stress the function.
"""


def get_input_value(function_code, test_code, test_type="positive"):
    prompt_type = "pass" if test_type == "positive" else "fail"
    
    prompt = f"""
    You're helping with unit testing.

    Given this function:
    {function_code}
    
    And this test code:
    {test_code}

    What value of x will make this test {prompt_type}? 
    
    Respond ONLY in this JSON format:
    {{"input": 4}}
    
    Do NOT include any code, markdown, or explanations. Just the JSON.
    """ 
    
    messages = [
        SystemMessage(content="You are a Python test assistant. Respond only with JSON."), 
        HumanMessage(content=prompt)
    ] 
    
    try:
        response = llm.invoke(messages) 
        # Extract JSON from mixed output
        parsed = extract_json_from_mixed_output(response.content)
        return parsed['input']
    except Exception as e:
        print(f"Error in get_input_value: {e}")
        # Return default values based on test type
        if test_type == "positive":
            return 4
        elif test_type == "negative":
            return "invalid_input"
        elif test_type == "edge_case":
            return 0
        elif test_type == "security":
            return None
        else:
            return 4


# 🔁 Feedback-Aware Input Generator (based on past test failure)
def get_feedback_aware_input(function_code, test_code, past_errors, test_type="security"):
    prompt = f"""
    You're helping improve fuzz testing for Python functions.

    Function under test:
    {function_code}

    Related test code:
    {test_code}

    A recent error occurred:
    {past_errors}

    What input value could further expose type coercion vulnerabilities, invalid types, or boundary violations?

    Respond ONLY in this JSON format:
    {{"input": <value>}}
    
    Do NOT include any code, markdown, or explanations. Just the JSON.
    """
    
    messages = [
        SystemMessage(content="You are a Python fuzz testing assistant. Respond only with JSON."),
        HumanMessage(content=prompt)
    ]
    
    try:
        response = llm.invoke(messages)
        parsed = extract_json_from_mixed_output(response.content)
        return parsed['input']
    except Exception as e:
        print(f"Error in get_feedback_aware_input: {e}")
        return None