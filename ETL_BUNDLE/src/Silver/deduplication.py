from pyspark.sql.functions import (
    col,
    row_number
)

from pyspark.sql.window import Window


def remove_duplicates(
    df,
    pk,
    order_column
):

    window_spec = (
        Window.partitionBy(pk)
        .orderBy(
            col(order_column).desc()
        )
    )

    return (
        df
        .withColumn(
            "rn",
            row_number().over(window_spec)
        )
        .filter(col("rn") == 1)
        .drop("rn")
    )