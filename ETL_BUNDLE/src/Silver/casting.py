from pyspark.sql.functions import col, lit, expr, try_to_date, try_to_timestamp
import os
import sys

sys.path.append("/Workspace/Users/shivaskrishna.jali@tcs.com/Configuration")

from schema_config import column_types



DATE_FORMAT = "dd-MM-yyyy HH:mm"
TIMESTAMP_FORMAT = "dd-MM-yyyy HH:mm"


def apply_casts(df, table_name, column_types):

    for column_name, datatype in column_types[table_name].items():

        if datatype == "date":
            df = df.withColumn(
                column_name,
                try_to_date(col(column_name), DATE_FORMAT)
            )

        elif datatype == "timestamp":
            df = df.withColumn(
                column_name,
                try_to_timestamp(
                    col(column_name),
                    lit(TIMESTAMP_FORMAT)
                )
            )

        else:
            df = df.withColumn(
                column_name,
                expr(
                    f"try_cast(`{column_name}` AS {datatype})"
                )
            )

    return df