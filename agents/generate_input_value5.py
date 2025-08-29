from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv
import os
from utils.file_utils import read_code, append_to_file
import json

# Load environment variables
load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

# Initialize the Groq LLM
llm = ChatGroq(
    api_key=groq_api_key,
    model="llama3-70b-8192",
    temperature=0,
    max_tokens=100,
)

def formated_test_case(target_test_case_path):
    # Read the test case code
    test_case_code = read_code(target_test_case_path)

    # Prepare messages for the LLM
    messages = [
        SystemMessage(
            content="You are a professional tester named Pytest. "
                    "Generate appropriate input values for test cases. "
                    "Return only the input values in JSON format."
        ),
        HumanMessage(
            content=f"""
            Test Case:
            {test_case_code}

            Generate input values that:
            1. Are valid for the function
            2. Cover edge cases
            3. Include both typical and boundary values

            Return only the input values in JSON format.
            """
        )
    ]

    # Get response from LLM
    response = llm.invoke(messages)
    
    # Extract the JSON content from the response
    try:
        json_content = response.content.split("```json")[1].split("```")[0].strip()
        parsed_response = json.loads(json_content)
    except:
        # If JSON extraction fails, use the entire response content
        parsed_response = {"input": response.content}

    # Format the test file with dynamic inputs
    formatted_code = f"""
from generate_input_value2 import get_pass_input, get_fail_input

def test_positive_case():
    input_value = get_pass_input()
    assert inc(input_value) == input_value + 1

def test_negative_case():
    input_value = get_fail_input()
    assert inc(input_value) != input_value + 1
    """

    # Append the formatted code to the test file
    append_to_file(target_test_case_path, formatted_code)

    return parsed_response['input']