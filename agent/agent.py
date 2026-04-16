from llm_client import ask_llm
from client.mcp_client import call_tool
import json


TOOLS = """
Available tools:

1. load_csv(file_path)
2. dataset_summary()
3. group_by(column, metric)
"""


def run_agent():

    while True:

        question = input("User: ")

        prompt = f"""
You are a data analysis agent.

{TOOLS}

User Question:
{question}

If a tool is needed return JSON:

{{
 "tool": "tool_name",
 "arguments": {{}}
}}

Otherwise answer normally.
"""

        response = ask_llm(prompt)

        print("LLM:", response)

        try:

            tool_data = json.loads(response)

            tool = tool_data["tool"]
            args = tool_data["arguments"]

            result = call_tool(tool, args)

            print("Tool Result:", result)

        except:
            print("Final Answer:", response)


if __name__ == "__main__":
    run_agent()