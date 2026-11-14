import sqlite3
import re

from langchain_ollama import ChatOllama
from langchain_core.tools import tool


# ==========================================
# 1. INITIALIZE SQLITE DATABASE
# ==========================================

conn = sqlite3.connect("agent_memory.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS memory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    information TEXT
)
""")

conn.commit()


# ==========================================
# 2. INITIALIZE THE LLM
# ==========================================

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# ==========================================
# 3. CALCULATOR TOOL
# ==========================================

@tool
def calculator(expression: str) -> str:
    """Perform a mathematical calculation."""

    try:
        if not re.match(r"^[0-9+\-*/().\s]+$", expression):
            return "Invalid mathematical expression."

        result = eval(expression)

        return f"Result: {result}"

    except Exception as e:
        return f"Error: {str(e)}"


# ==========================================
# 4. MEMORY SEARCH TOOL
# ==========================================

@tool
def search_memory(query: str) -> str:
    """Search previously stored information."""

    cursor.execute(
        "SELECT information FROM memory WHERE information LIKE ?",
        (f"%{query}%",)
    )

    results = cursor.fetchall()

    if results:
        return "\n".join(row[0] for row in results)

    return "No relevant information found."


# ==========================================
# 5. SAVE MEMORY
# ==========================================

def save_memory(information: str):

    cursor.execute(
        "INSERT INTO memory (information) VALUES (?)",
        (information,)
    )

    conn.commit()


# ==========================================
# 6. REGISTER TOOLS
# ==========================================

tools = [
    calculator,
    search_memory
]

llm_with_tools = llm.bind_tools(tools)


# ==========================================
# 7. RUN AGENT
# ==========================================

def run_agent(user_query):

    print(f"\nUser: {user_query}")

    # Store the user's name
    if user_query.lower().startswith("my name is"):
        save_memory(user_query)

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
# 8. INTERACTIVE LOOP
# ==========================================

if __name__ == "__main__":

    print("🧠 AI Agent with Memory Started!")
    print("Type 'exit' to stop.\n")

    while True:

        user_query = input("You: ")

        if user_query.lower() == "exit":
            print("Goodbye!")
            break

        run_agent(user_query)