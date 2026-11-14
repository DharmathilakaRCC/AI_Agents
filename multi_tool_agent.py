import subprocess
import time
import os
import platform
import datetime
import pyautogui

from langchain_ollama import ChatOllama
from langchain_core.tools import tool


# ==========================================
# 1. INITIALIZE THE LLM
# ==========================================

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# ==========================================
# 2. CALCULATOR TOOL
# ==========================================

@tool
def calculator(expression: str) -> str:
    """Open Windows Calculator and perform a mathematical calculation."""

    subprocess.Popen("calc.exe")
    time.sleep(2)

    pyautogui.write(expression)
    pyautogui.press("enter")

    return f"Calculated: {expression}"


# ==========================================
# 3. DATE AND TIME TOOL
# ==========================================

@tool
def get_date_time() -> str:
    """Get the current date and time."""

    now = datetime.datetime.now()

    return now.strftime(
        "Current date and time: %Y-%m-%d %H:%M:%S"
    )


# ==========================================
# 4. NOTEPAD TOOL
# ==========================================

@tool
def open_notepad(text: str) -> str:
    """Open Windows Notepad and write the provided text."""

    subprocess.Popen("notepad.exe")
    time.sleep(2)

    pyautogui.write(text)

    return f"Opened Notepad and wrote: {text}"


# ==========================================
# 5. FILE SEARCH TOOL
# ==========================================

@tool
def search_files(directory: str, extension: str = "") -> str:
    """Search for files in a directory."""

    found_files = []

    try:
        for root, dirs, files in os.walk(directory):
            for file in files:

                if not extension or file.lower().endswith(
                    extension.lower()
                ):
                    found_files.append(
                        os.path.join(root, file)
                    )

        if found_files:
            return "\n".join(found_files)

        return "No matching files found."

    except Exception as e:
        return f"Error: {str(e)}"


# ==========================================
# 6. FILE CREATION TOOL
# ==========================================

@tool
def create_file(file_path: str, content: str) -> str:
    """Create a text file and write the provided content."""

    try:
        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(content)

        return f"File created successfully: {file_path}"

    except Exception as e:
        return f"Error creating file: {str(e)}"


# ==========================================
# 7. SYSTEM INFORMATION TOOL
# ==========================================

@tool
def system_information() -> str:
    """Get basic computer system information."""

    return f"""
Operating System: {platform.system()} {platform.release()}
Version: {platform.version()}
Processor: {platform.processor()}
Machine: {platform.machine()}
"""


# ==========================================
# 8. REGISTER TOOLS
# ==========================================

tools = [
    calculator,
    get_date_time,
    open_notepad,
    search_files,
    create_file,
    system_information
]

llm_with_tools = llm.bind_tools(tools)


# ==========================================
# 9. RUN AGENT
# ==========================================

def run_agent(user_query):

    print(f"\nUser: {user_query}")

    response = llm_with_tools.invoke(user_query)

    if response.tool_calls:

        for tool_call in response.tool_calls:

            tool_name = tool_call["name"]
            tool_args = tool_call["args"]

            for tool_item in tools:

                if tool_item.name == tool_name:

                    result = tool_item.invoke(tool_args)

                    print(f"\nTool: {tool_name}")
                    print(f"Result: {result}")

    else:
        print("\nAgent:", response.content)


# ==========================================
# 10. INTERACTIVE LOOP
# ==========================================

if __name__ == "__main__":

    print("🤖 Multi-Tool AI Agent Started!")
    print("Type 'exit' to stop.\n")

    while True:

        user_query = input("You: ")

        if user_query.lower() == "exit":
            print("Goodbye!")
            break

        run_agent(user_query)