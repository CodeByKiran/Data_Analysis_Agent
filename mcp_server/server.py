from mcp.server.fastmcp import FastMCP
import pandas as pd

mcp = FastMCP("DataAnalysisServer")

df = None


@mcp.tool()
def load_csv(file_path: str) -> str:
    """Load a CSV dataset"""
    global df
    df = pd.read_csv(file_path)
    return f"Dataset loaded with {df.shape[0]} rows and {df.shape[1]} columns."


@mcp.tool()
def dataset_summary() -> dict:
    """Return dataset summary"""
    global df

    if df is None:
        return {"error": "Dataset not loaded"}

    return {
        "rows": df.shape[0],
        "columns": list(df.columns),
        "preview": df.head().to_dict()
    }


@mcp.tool()
def group_by(column: str, metric: str) -> dict:
    """Group dataset by a column and sum a metric"""
    global df

    if df is None:
        return {"error": "Dataset not loaded"}

    result = df.groupby(column)[metric].sum()

    return result.to_dict()


if __name__ == "__main__":
    mcp.run(transport="streamable-http")