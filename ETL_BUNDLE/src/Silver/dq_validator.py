from pyspark.sql.functions import (
    col,
    lit,
    when,
    concat_ws,
    length
)
def validate(df, rules):

    failure_cols = []

    # Not Null
    for c in rules.get("not_null", []):

        reason_col = when(
            col(c).isNull() | col(c).cast("string").rlike("^[\\s\\u00A0\\u200B]*$"),
            lit(f"{c}_null")
        )

        failure_cols.append(reason_col)

    # Regex
    for c, pattern in rules.get(
        "regex",
        {}
    ).items():

        reason_col = when(
            ~col(c).rlike(pattern),
            lit(f"{c}_regex failed")
        )

        failure_cols.append(reason_col)

    # Greater Than
    for c, value in rules.get(
        "gt",
        {}
    ).items():

        reason_col = when(
            col(c) <= value,
            lit(f"{c}_gt_{value}")
        )

        failure_cols.append(reason_col)

    # Less Than or Equal
    for c, value in rules.get(
        "lte",
        {}
    ).items():

        reason_col = when(
            col(c) > value,
            lit(f"{c}_lte_{value}")
        )

        failure_cols.append(reason_col)

    # Between (inclusive)
    for c, bounds in rules.get(
        "between",
        {}
    ).items():

        low, high = bounds

        reason_col = when(
            (col(c) < low) | (col(c) > high),
            lit(f"{c}_not between_{low}_{high}")
        )

        failure_cols.append(reason_col)

    # Length [min, max] — max may be None
    for c, bounds in rules.get(
        "length",
        {}
    ).items():

        min_len, max_len = bounds

        len_col = length(col(c).cast("string"))

        condition = len_col < min_len
        if max_len is not None:
            condition = condition | (len_col > max_len)

        reason_col = when(
            condition,
            lit(f"{c}_length_{min_len}_{max_len if max_len is not None else 'inf'}")
        )

        failure_cols.append(reason_col)

    # Allowed Values
    for c, values in rules.get(
        "allowed_values",
        {}
    ).items():

        reason_col = when(
            ~col(c).isin(values),
            lit(f"{c}_not matching allowed_values")
        )

        failure_cols.append(reason_col)

    df_with_reason = df.withColumn(
        "dq_failure_reason",
        concat_ws(",", *failure_cols)
    )

    valid_df = (
        df_with_reason
        .filter(
            col("dq_failure_reason") == ""
        )
        .drop("dq_failure_reason")

    )

    invalid_df = (
        df_with_reason
        .filter(
            col("dq_failure_reason") != ""
        )
    )

    return valid_df, invalid_df