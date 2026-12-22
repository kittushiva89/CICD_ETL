
from pyspark.sql.functions import col

def product_category_join(spark, products_df):

    category_df = spark.read.table(
        "ecommerce.bronze.product_category_translation"
    ).dropDuplicates(["product_category_name"])

    return (
        products_df.alias("p")
        .join(
            category_df.alias("c"),
            col("p.product_category_name")
            == col("c.product_category_name"),
            "left"
        )
        .select(
            "p.*",
            col("c.product_category_name_english")
        )
    )