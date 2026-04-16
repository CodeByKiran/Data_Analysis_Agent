import httpx

MCP_URL = "http://localhost:8000/mcp"


def call_tool(tool_name, arguments):

    payload = {
        "method": "tools/call",
        "params": {
            "name": tool_name,
            "arguments": arguments
        }
    }

    response = httpx.post(MCP_URL, json=payload)

    return response.json()