from .data_tools import df


def analyze_categorical_distribution(column):

    result = df[column].value_counts().head(10)

    return result.to_dict()


def analyze_numeric_statistics(column):

    stats = df[column].describe()

    return stats.to_dict()