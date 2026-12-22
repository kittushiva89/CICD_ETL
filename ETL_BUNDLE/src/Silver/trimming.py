from pyspark.sql import functions as F

def clean_string_columns(df):
    for c, t in df.dtypes:
        if t == "string":
            df = df.withColumn(
                c,
                F.when(
                    F.col(c).rlike("^[\\s\\u00A0\\u200B]*$"),
                    None
                ).otherwise(
                    F.trim(F.col(c))
                )
            )
    return df