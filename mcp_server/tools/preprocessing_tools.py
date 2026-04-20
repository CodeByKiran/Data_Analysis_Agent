from mcp_server.tools.data_tools import df


def fill_missing_values(column, method="mean"):
    """
    Fill missing values in a column.

    Methods:
    mean
    median
    mode
    """

    if column not in df.columns:
        return {"error": "column not found"}

    if method == "mean":
        df[column].fillna(df[column].mean(), inplace=True)

    elif method == "median":
        df[column].fillna(df[column].median(), inplace=True)

    elif method == "mode":
        df[column].fillna(df[column].mode()[0], inplace=True)

    return {"status": f"missing values filled for {column}"}


def remove_rows_with_missing_values(column):

    before = len(df)

    df.dropna(subset=[column], inplace=True)

    after = len(df)

    return {"rows_removed": before - after}