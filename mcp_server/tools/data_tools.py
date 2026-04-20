import matplotlib.pyplot as plt
import pandas as pd
import chardet

df = None


# -----------------------------
# Helper: Column Validation
# -----------------------------
def validate_columns(*columns):
    """
    Internal helper function.

    Validates whether the provided column names exist in the dataset.
    Prevents the agent from using non-existent or hallucinated column names.

    Returns:
        None if all columns exist
        error dictionary if any column is missing
    """

    global df

    missing = [col for col in columns if col not in df.columns]

    if missing:
        return {
            "error": f"Columns not found: {missing}",
            "available_columns": list(df.columns)
        }

    return None


# -----------------------------
# Load Dataset
# -----------------------------
def load_dataset_csv(file_path: str):
    """
    Tool: load_csv

    Description:
    Loads a CSV dataset into memory so it can be analyzed by the agent.

    Capabilities:
    - Automatically detects file encoding using chardet
    - Loads dataset using pandas
    - Returns dataset size and column names

    Must be called BEFORE any analysis tools.

    Example use cases:
    - Load dataset
    - Initialize analysis session
    """

    global df

    with open(file_path, "rb") as f:
        raw_data = f.read(10000)
        result = chardet.detect(raw_data)
        encoding = result["encoding"]

    print("Detected encoding:", encoding)

    try:
        df = pd.read_csv(file_path, encoding=encoding, encoding_errors="ignore")

    except Exception:

        df = pd.read_csv(
            file_path,
            encoding="ISO-8859-1",
            encoding_errors="ignore"
        )

        encoding = "ISO-8859-1"

    return {
        "message": "Dataset loaded successfully",
        "encoding_used": encoding,
        "rows": len(df),
        "columns": list(df.columns)
    }


# -----------------------------
# Dataset Summary
# -----------------------------
def get_dataset_overview():
    """
    Tool: get_dataset_overview

    Description:
    Provides a high-level overview of the dataset.

    Returns:
    - number of rows
    - list of columns
    - numeric columns
    - categorical columns
    - preview of first 5 rows

    Useful for:
    - understanding dataset structure
    - identifying numeric vs categorical features
    """

    global df

    if df is None:
        return {"error": "dataset not loaded"}

    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    categorical_cols = df.select_dtypes(exclude="number").columns.tolist()

    return {
        "rows": df.shape[0],
        "columns": list(df.columns),
        "numeric_columns": numeric_cols,
        "categorical_columns": categorical_cols,
        "preview": df.head(5).to_dict()
    }


# -----------------------------
# Dataset Schema
# -----------------------------
def get_dataset_schema():
    """
    Tool: get_dataset_schema

    Description:
    Returns the data type of every column in the dataset.

    Useful for:
    - identifying numeric columns
    - identifying categorical columns
    - understanding data structure
    """

    global df

    if df is None:
        return {"error": "dataset not loaded"}

    return {
        "columns": list(df.columns),
        "dtypes": df.dtypes.astype(str).to_dict()
    }


# -----------------------------
# Group By Analysis
# -----------------------------
def aggregate_by_column(column: str, metric: str, agg: str = "mean"):
    """
    Tool: group_by

    Description:
    Performs grouped aggregation analysis.

    Supported aggregations:
    - mean
    - sum
    - count
    - median

    Example queries this tool can answer:
    - Average selling price by car brand
    - Number of cars by transmission type
    - Median price by model

    Returns top 10 results sorted by value.
    """

    global df

    if df is None:
        return {"error": "dataset not loaded"}

    validation = validate_columns(column, metric)
    if validation:
        return validation

    try:

        if agg == "mean":
            result = df.groupby(column)[metric].mean()

        elif agg == "sum":
            result = df.groupby(column)[metric].sum()

        elif agg == "count":
            result = df.groupby(column)[metric].count()

        elif agg == "median":
            result = df.groupby(column)[metric].median()

        else:
            return {"error": "Unsupported aggregation type"}

        result = result.sort_values(ascending=False).head(10)

        return result.to_dict()

    except Exception as e:
        return {"error": str(e)}


# -----------------------------
# Run Flexible Pandas Queries
# -----------------------------
def execute_pandas_query(query: str):
    """
    Tool: run_pandas

    Description:
    Executes advanced pandas queries for complex analysis
    that cannot be handled by other tools.

    Example uses:
    - custom filtering
    - multi-step aggregation
    - sorting operations

    Input:
    A valid pandas query using dataframe 'df'.
    """

    global df

    if df is None:
        return {"error": "dataset not loaded"}

    try:

        result = eval(query, {"df": df, "pd": pd})

        if isinstance(result, pd.DataFrame):
            return result.head(10).to_dict()

        if isinstance(result, pd.Series):
            return result.head(10).to_dict()

        return str(result)

    except Exception as e:
        return {"error": str(e)}


# -----------------------------
# Filter Rows
# -----------------------------
def filter_dataset_rows(column: str, operator: str, value):
    """
    Tool: filter_rows

    Description:
    Filters dataset rows based on a condition.

    Supported operators:
    >  greater than
    <  less than
    == equal

    Example queries:
    - Cars with odometer < 20000
    - Cars with sellingprice > 50000
    """

    global df

    if df is None:
        return {"error": "dataset not loaded"}

    validation = validate_columns(column)
    if validation:
        return validation

    try:

        if operator == ">":
            result = df[df[column] > value]

        elif operator == "<":
            result = df[df[column] < value]

        elif operator == "==":
            result = df[df[column] == value]

        else:
            return {"error": "Unsupported operator"}

        return result.head(10).to_dict()

    except Exception as e:
        return {"error": str(e)}


# -----------------------------
# Visualization Tool
# -----------------------------
def generate_bar_chart(column: str, metric: str):
    """
    Tool: plot_chart

    Description:
    Generates a bar chart visualization showing the relationship
    between a categorical column and a numeric metric.

    Example:
    - Average selling price by car brand
    - Average mileage by transmission type
    """

    global df

    if df is None:
        return {"error": "dataset not loaded"}

    validation = validate_columns(column, metric)
    if validation:
        return validation

    try:

        result = df.groupby(column)[metric].mean()
        result = result.sort_values(ascending=False).head(10)

        result.plot(kind="bar")

        plt.title(f"{metric} by {column}")
        plt.xticks(rotation=45)
        plt.tight_layout()

        plt.show()

        return {"status": "chart generated"}

    except Exception as e:
        return {"error": str(e)}