import json
import asyncio
import re

from agent.llm_client import ask_llm
from client.mcp_client import MCPClient

print("Initializing the Agent ...")

# ---------------------------
# Conversation Memory
# ---------------------------

conversation_memory = [
    {
        "role": "system",
        "content": """
You are an AI Data Analysis Agent.

You help users analyze datasets using tools.

Rules:
- Use tools whenever needed.
- If calling a tool return ONLY JSON.
- Do NOT explain when returning JSON.
- If enough information exists, provide the FINAL ANSWER.
"""
    }
]

# ---------------------------
# Available Tools Description
# ---------------------------

TOOLS = """
Available Tools:

1. load_dataset_csv(file_path)
Loads a CSV dataset.

2. get_dataset_schema()
Returns column names and data types.

3. get_dataset_overview()
Returns row count, column count, numeric & categorical columns.

4. aggregate_by_column(column, metric, agg)
Grouped aggregation.

Arguments:
column -> grouping column
metric -> numeric column
agg -> mean, sum, count, min, max

5. filter_dataset_rows(column, operator, value)

Operators:
>, <, >=, <=, ==, !=

6. execute_pandas_query(query)
Executes advanced pandas queries.

7. generate_bar_chart(column, metric)

8. fill_missing_values(column, method)

Methods:
mean, median, mode

9. remove_rows_with_missing_values(column)

10. analyze_categorical_distribution(column)

11. analyze_numeric_statistics(column)

12. train_machine_learning_model(target_column)
Automatically trains a model.
"""

print("Reading available tools...")

mcp_client = MCPClient()


# ---------------------------
# Extract JSON safely
# ---------------------------

def clean_json(response: str):

    response = response.strip()

    response = response.replace("```json", "")
    response = response.replace("```", "")

    match = re.search(r"\{.*\}", response, re.DOTALL)

    if match:
        return match.group(0)

    return response


# ---------------------------
# Agent Runner
# ---------------------------

def run_agent():

    print("Agent Running ....")
    print("Type 'exit' to stop\n")

    while True:

        question = input("User: ")

        if question.lower() in ["exit", "quit"]:
            print("Agent stopped.")
            break

        # Add user message to memory
        conversation_memory.append({
            "role": "user",
            "content": question
        })

        while True:

            prompt = f"""
You are an AI Data Analysis Agent.

TOOLS:
{TOOLS}

Conversation Memory:
{json.dumps(conversation_memory, indent=2)}

Rules:
- If tool is needed return ONLY JSON
- JSON format:

{{
 "tool": "tool_name",
 "arguments": {{}}
}}

- If enough information exists return FINAL ANSWER.
"""

            response = ask_llm(prompt)

            print("\nLLM Response:\n", response)

            # Save LLM response to memory
            conversation_memory.append({
                "role": "assistant",
                "content": response
            })

            try:

                cleaned = clean_json(response)

                tool_data = json.loads(cleaned)

                tool = tool_data["tool"]
                args = tool_data["arguments"]

                print(f"\n⚙️ Executing Tool: {tool}")

                result = asyncio.run(mcp_client.call_tool(tool, args))

                print("\n===== TOOL RESULT =====")

                if result.content:

                    tool_output = result.content[0].text

                    try:
                        parsed = json.loads(tool_output)
                        print(json.dumps(parsed, indent=2))
                    except:
                        print(tool_output)

                    print("=======================\n")

                    # Save tool result to memory
                    conversation_memory.append({
                        "role": "assistant",
                        "content": f"Tool {tool} returned:\n{tool_output}"
                    })

                else:

                    print("Tool returned no content")

                    conversation_memory.append({
                        "role": "assistant",
                        "content": "Tool returned no content"
                    })

            except Exception:

                print("\n X---X--X---Final Answer:\n")
                print(response)
                break

        # Limit memory size (avoid huge prompts)
        if len(conversation_memory) > 30:
            conversation_memory[:] = conversation_memory[-30:]


# ---------------------------
# Start Agent
# ---------------------------

if __name__ == "__main__":
    run_agent()