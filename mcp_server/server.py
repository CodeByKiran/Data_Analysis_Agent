from mcp.server.fastmcp import FastMCP

import mcp_server.tools.data_tools as data_tools

mcp = FastMCP("DataAnalysisServer")


@mcp.tool()
def load_csv(file_path: str):
    return data_tools.load_csv(file_path)


@mcp.tool()
def dataset_summary():
    return data_tools.dataset_summary()


@mcp.tool()
def group_by(column: str, metric: str):
    return data_tools.group_by(column, metric)


if __name__ == "__main__":
    mcp.run(transport="streamable-http")