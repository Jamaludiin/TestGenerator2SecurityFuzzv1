# working

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv
import os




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

# Define the output parser
parser = JsonOutputParser(key_name="input")

# Define messages

def get_pass_input():
    pass_messages = [
        SystemMessage(
            content="You are a professional tester and knowledgeable assistant named Pytest. "
                    "You always respond concisely with only the correct input in JSON format."
        ),
        HumanMessage(
            content="""
    You're helping with unit testing.

    Given the test code below:

    ```python
    def inc(x):
        return x + 1

    def test_answer():
        assert inc(x) == 5
    What value of x will make this test pass?
    Respond ONLY in this JSON format:

    {"input": 4} """ ) ]



    response = llm.invoke(pass_messages)
    parsed_response = parser.invoke(response)
    print("Input to make the test pass:", parsed_response['input'])


    return parsed_response['input']




#============

def get_fail_input():
    fail_messages = [
        SystemMessage(
            content="You are a professional tester and knowledgeable assistant named Pytest. "
                    "You always respond concisely with only the correct input in JSON format."
        ),
        HumanMessage(
            content="""
    You're helping with unit testing.

    Given the test code below:

    ```python
    def inc(x):
        return x + 1

    def test_answer():
        assert inc(x) == 5
    What value of x will make this test fail?
    Respond ONLY in this JSON format:

    {"input": 4} """ ) ]


    response = llm.invoke(fail_messages)
    parsed_response = parser.invoke(response)
    print("Input to make the test fail:", parsed_response['input'])


    return parsed_response['input']




    #============
def get_security_input():
    messages = [
        SystemMessage(
            content="You are a professional fuzz tester focused on discovering security vulnerabilities "
                    "in Python functions. Think like a hacker."
        ),
        HumanMessage(
            content="""
    Given this function:

    ```python
    def inc(x):
        return x + 1
    What input could cause it to crash, raise an exception, or reveal a potential security issue (e.g., code injection, type confusion, abuse of dunder methods)?

    Respond ONLY in this format:

    {"input": <malicious_input>}
    """
    )
    ]
    response = llm.invoke(messages)
    parsed = parser.invoke(response)
    print("🔐 Security input generated:", parsed["input"])
    return parsed["input"]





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

        Respond in this JSON format only:
        {{"input": <value>}}
    """
    
    messages = [
        SystemMessage(content="You are a Python fuzz testing assistant."),
        HumanMessage(content=prompt)
    ]
    
    response = llm.invoke(messages)
    parsed = parser.invoke(response)
    return parsed['input']
