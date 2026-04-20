import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.linear_model import LinearRegression, LogisticRegression

from mcp_server.tools.data_tools import df


def auto_train_model(target_column=None):

    global df

    if df is None:
        return {"error": "dataset not loaded"}

    data = df.copy()

    # -------------------------
    # Detect Target Column
    # -------------------------

    if target_column is None:

        candidates = [
            c for c in data.columns
            if any(
                keyword in c.lower()
                for keyword in ["price", "target", "label", "sale", "value"]
            )
        ]

        if not candidates:
            return {
                "error": "Could not automatically detect target column",
                "columns": list(data.columns)
            }

        target_column = candidates[0]

    # -------------------------
    # Detect Task Type
    # -------------------------

    if pd.api.types.is_numeric_dtype(data[target_column]):
        task = "regression"
    else:
        task = "classification"

    # -------------------------
    # Prepare Features
    # -------------------------

    X = data.drop(columns=[target_column])
    y = data[target_column]

    # Encode categorical columns
    for col in X.select_dtypes(include="object").columns:
        le = LabelEncoder()
        X[col] = le.fit_transform(X[col].astype(str))

    # Encode target if classification
    if task == "classification":
        le = LabelEncoder()
        y = le.fit_transform(y.astype(str))

    # -------------------------
    # Train Test Split
    # -------------------------

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2
    )

    # -------------------------
    # Model Selection
    # -------------------------

    if task == "regression":

        if len(data) < 50000:
            model = LinearRegression()
            model_name = "LinearRegression"
        else:
            model = RandomForestRegressor()
            model_name = "RandomForestRegressor"

    else:

        if len(data) < 50000:
            model = LogisticRegression(max_iter=1000)
            model_name = "LogisticRegression"
        else:
            model = RandomForestClassifier()
            model_name = "RandomForestClassifier"

    # -------------------------
    # Train Model
    # -------------------------

    model.fit(X_train, y_train)

    score = model.score(X_test, y_test)

    return {
        "task": task,
        "target_column": target_column,
        "model_used": model_name,
        "model_score": float(score),
        "features_used": list(X.columns)
    }