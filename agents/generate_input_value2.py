# working

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv
import os
from utils.file_utils import read_code, append_to_file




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

 

def formated_test_case(target_test_case_path):
    # === Read function code ===
    test_case_code = read_code(target_test_case_path)


    # Define messages


    pass_messages = [
        SystemMessage(
            content="You are a professional tester and knowledgeable assistant named Pytest. "
                    "You always respond concisely with only the correct input in JSON format."
        ),
        HumanMessage(
            content="""
    You're helping with unit testing.

    Given the test cases below:

    {test_case_code}

    make this test cases correct and runable
    # this should get the testinputs from generate_input_value2
    from generate_input_value2 import get_pass_input, get_fail_input

    so, instead of passing constant input let the values come from the get_pass_input if is positive test and get_fail_input if is negative test:

     """ ) ]



    response = llm.invoke(pass_messages)
    #parsed_response = parser.invoke(response)
    #print("Corrected test:", parsed_response['input'])



    # parsed_response['input']

    # === File paths ===

    # === Save test cases to test file ===
    append_to_file(target_test_case_path, response.content)


