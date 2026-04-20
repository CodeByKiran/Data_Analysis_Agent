from tools.data_tools import df


def categorical_analysis(column):

    result = df[column].value_counts().head(10)

    return result.to_dict()


def numerical_analysis(column):

    stats = df[column].describe()

    return stats.to_dict()