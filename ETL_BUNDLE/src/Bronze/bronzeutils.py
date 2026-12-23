from pyspark.sql.functions import col, current_timestamp


def load_bronze(
    spark,
    source_path,
    target_table
):

    df = (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .option("mergeSchema", "true")
        
        .csv(source_path)
    )

    bronze_df = (
        df
        .withColumn(
            "ingestion_timestamp",
            current_timestamp()
        )
        .withColumn(
            "source_file",
            col("_metadata.file_path")
        )
    )

    (
        bronze_df
        .write
        .format("delta")
        .mode("overwrite")
        .saveAsTable(target_table)
    )

    return bronze_df