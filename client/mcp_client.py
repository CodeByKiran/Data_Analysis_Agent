import asyncio
from mcp.client.streamable_http import streamable_http_client
from mcp.client.session import ClientSession


class MCPClient:

    def __init__(self):
        self.url = "http://localhost:8000/mcp"

    async def call_tool(self, name, arguments):

        async with streamable_http_client(self.url) as (read, write, _):
            async with ClientSession(read, write) as session:

                await session.initialize()

                result = await session.call_tool(name, arguments)

                return result