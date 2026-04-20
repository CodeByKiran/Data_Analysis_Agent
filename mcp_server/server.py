from mcp.server.fastmcp import FastMCP

# Import tool modules
import mcp_server.tools.data_tools as data_tools
import mcp_server.tools.preprocessing_tools as preprocessing_tools
import mcp_server.tools.statistical_tools as statistical_tools
import mcp_server.tools.ml_tools as ml_tools


# Initialize MCP Server
mcp = FastMCP("DataAnalysisServer")


# ==============================
# DATA LOADING
# ==============================

@mcp.tool()
def load_dataset_csv(file_path: str):
    """
    Load a CSV dataset into memory.

    Use this tool when the user provides a dataset path
    or asks to load a dataset for analysis.
    """
    return data_tools.load_dataset_csv(file_path)


@mcp.tool()
def get_dataset_overview():
    """
    Returns a high-level overview of the dataset.

    Includes:
    - number of rows
    - number of columns
    - preview of the dataset
    - numeric columns
    - categorical columns
    """
    return data_tools.get_dataset_overview()


@mcp.tool()
def get_dataset_schema():
    """
    Returns dataset schema including column names and data types.

    Use when the user asks about:
    - column types
    - schema
    - structure of the dataset
    """
    return data_tools.get_dataset_schema()


# ==============================
# DATA ANALYSIS
# ==============================

@mcp.tool()
def aggregate_by_column(column: str, metric: str, agg: str = "mean"):
    """
    Perform grouped aggregation analysis.

    Example:
    Average selling price per car brand.

    Arguments:
    column -> grouping column
    metric -> numeric column to aggregate
    agg -> aggregation method (mean, sum, count, max, min)
    """
    return data_tools.aggregate_by_column(column, metric, agg)


@mcp.tool()
def execute_pandas_query(query: str):
    """
    Execute advanced pandas queries.

    Use this tool for complex analysis that cannot
    be performed using basic tools.
    """
    return data_tools.execute_pandas_query(query)


@mcp.tool()
def filter_dataset_rows(column: str, operator: str, value):
    """
    Filter dataset rows based on conditions.

    Operators supported:
    >, <, ==, !=, >=, <=
    """
    return data_tools.filter_dataset_rows(column, operator, value)


# ==============================
# VISUALIZATION
# ==============================

@mcp.tool()
def generate_bar_chart(column: str, metric: str):
    """
    Generate a bar chart visualization.

    Useful for:
    - comparing categories
    - grouped metric visualization
    """
    return data_tools.generate_bar_chart(column, metric)


# ==============================
# DATA CLEANING
# ==============================

@mcp.tool()
def fill_missing_values(column: str, method: str = "mean"):
    """
    Fill missing values in a column.

    Methods supported:
    - mean
    - median
    - mode
    """
    return preprocessing_tools.fill_mising_values(column, method)


@mcp.tool()
def remove_rows_with_missing_values(column: str):
    """
    Remove rows that contain missing values in a column.
    """
    return preprocessing_tools.remove_rows_with_missing_values(column)


# ==============================
# STATISTICAL ANALYSIS
# ==============================

@mcp.tool()
def analyze_categorical_distribution(column: str):
    """
    Analyze frequency distribution of a categorical column.

    Returns:
    - value counts
    - percentage distribution
    """
    return statistical_tools.analyze_categorical_distribution(column)


@mcp.tool()
def analyze_numeric_statistics(column: str):
    """
    Generate statistical summary for a numeric column.

    Includes:
    - mean
    - median
    - std
    - min
    - max
    """
    return statistical_tools.analyze_numeric_statistics(column)


# ==============================
# MACHINE LEARNING
# ==============================

@mcp.tool()
def auto_train_model(target_column: str | None = None):
    """
    Automatically train a machine learning model.

    The system will:
    - detect categorical and numeric features
    - choose regression or classification
    - select an appropriate ML algorithm
    - return model accuracy

    Optional:
    target_column -> column to predict
    """
    return ml_tools.auto_train_model(target_column)


# ==============================
# RUN SERVER
# ==============================

if __name__ == "__main__":
    mcp.run(transport="streamable-http")