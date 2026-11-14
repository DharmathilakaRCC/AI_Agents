import pyautogui
import subprocess
import time

from langchain_ollama import ChatOllama
from langchain_core.tools import tool


# -----------------------------
# 1. Initialize the LLM
# -----------------------------
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# -----------------------------
# 2. Calculator Tool
# -----------------------------
@tool
def calculator(expression: str) -> str:
    """
    Opens Windows Calculator and performs a mathematical calculation.

    Input should be a mathematical expression such as:
    25 * 4
    """

    # Open Windows Calculator
    subprocess.Popen("calc.exe")

    # Wait for Calculator to open
    time.sleep(2)

    # Type the calculation
    pyautogui.write(expression)

    # Press Enter
    pyautogui.press("enter")

    return f"Calculator opened and calculated: {expression}"


# -----------------------------
# 3. Register Tool with LLM
# -----------------------------
tools = [calculator]

llm_with_tools = llm.bind_tools(tools)


# -----------------------------
# 4. Agent Execution Loop
# -----------------------------
def run_agent(user_query):

    print(f"\nUser: {user_query}")

    response = llm_with_tools.invoke(user_query)

    # Check whether the LLM wants to use a tool
    if response.tool_calls:

        for tool_call in response.tool_calls:

            if tool_call["name"] == "calculator":

                result = calculator.invoke(
                    tool_call["args"]
                )

                print("Tool Result:", result)

    else:
        print("Agent:", response.content)


# -----------------------------
# 5. Run and Test
# -----------------------------
if __name__ == "__main__":

    run_agent("Calculate 25 times 4")