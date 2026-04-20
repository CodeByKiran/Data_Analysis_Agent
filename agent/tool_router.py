import json
from client.mcp_client import call_tool


def execute_tool(llm_response):

    try:
        data = json.loads(llm_response)

        tool = data["tool"]
        args = data["arguments"]

        result = call_tool(tool, args)

        return result

    except Exception:
        return None