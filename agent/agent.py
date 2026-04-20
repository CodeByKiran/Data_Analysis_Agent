import json
import asyncio
import re

from agent.llm_client import ask_llm
from client.mcp_client import MCPClient


print("Initializing the Agent ...")

TOOLS = """
Available tools:

1. load_csv(file_path)
2. dataset_summary()
3. group_by(column, metric)
"""

print("Read the available tools...")

mcp_client = MCPClient()


def clean_json(response: str):
    """
    Extract JSON from LLM response even if explanation text exists
    """

    response = response.strip()

    response = response.replace("```json", "").replace("```", "")

    match = re.search(r"\{.*\}", response, re.DOTALL)

    if match:
        return match.group(0)

    return response


def run_agent():

    print("Agent Running ....")
    print("Type 'exit' to stop\n")

    while True:

        question = input("User: ")

        if question.lower() in ["exit", "quit"]:
            print("Agent stopped.")
            break

        # conversation memory
        conversation = f"User Question: {question}\n"

        while True:

            prompt = f"""
You are an AI Data Analysis Agent.

You can use tools to analyze datasets.

TOOLS:
{TOOLS}

Conversation so far:
{conversation}

Rules:
- If a tool is needed return ONLY JSON.
- Do NOT explain if returning JSON.

Format:

{{
 "tool": "tool_name",
 "arguments": {{}}
}}

If you already have enough information,
give the FINAL ANSWER in plain text.
"""

            response = ask_llm(prompt)

            print("\nLLM Response:\n", response)

            try:

                cleaned = clean_json(response)

                tool_data = json.loads(cleaned)

                tool = tool_data["tool"]
                args = tool_data["arguments"]

                print(f"\n⚙️ Executing Tool: {tool}")

                dataset_path = "datasets/car_prices.csv"

                print("Loading dataset...")

                result = asyncio.run(mcp_client.call_tool(tool, args))

                print("\n===== TOOL RESULT =====")

                if result.content:

                    tool_output = result.content[0].text

                    try:
                        parsed = json.loads(tool_output)
                        print(json.dumps(parsed, indent=2))
                    except:
                        print(tool_output)

                    # send tool result back to LLM
                    conversation += f"\nTool {tool} returned:\n{tool_output}\n"

                else:
                    print("Tool returned no content")
                    conversation += "\nTool returned no content\n"

                print("=======================\n")

            except Exception:

                print("\n✅ Final Answer:\n")
                print(response)
                break


if __name__ == "__main__":
    run_agent()