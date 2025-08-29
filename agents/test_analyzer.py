# agents/test_analyzer.py

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
import os
from dotenv import load_dotenv

load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")
llm = ChatGroq(
    api_key=groq_api_key,
    model="llama3-70b-8192",
    temperature=0.2,
    max_tokens=1500,
)

def analyze_test_feedback(results):
    flat_logs = "\n---\n".join(
        f"Iteration {r['iteration']}\n{r.get('stdout', '')}\n{r.get('stderr', '')}"
        for r in results
    )
    prompt = f"""
You are a software testing analyst and security auditor.

Here are test logs:

{flat_logs}

Analyze:
- Which tests passed/failed?
- Did any fail due to exceptions (e.g., TypeError, SyntaxError)?
- Any signs of malicious inputs (e.g., code injection)?
- Recommend how to harden the function.
"""
    messages = [SystemMessage(content="You are a QA expert."), HumanMessage(content=prompt)]
    response = llm.invoke(messages)
    return response.content