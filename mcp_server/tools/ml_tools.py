from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from tools.data_tools import df


def train_price_model():

    X = df[["year", "odometer"]]
    y = df["sellingprice"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2
    )

    model = RandomForestRegressor()

    model.fit(X_train, y_train)

    score = model.score(X_test, y_test)

    return {"model_accuracy": score}