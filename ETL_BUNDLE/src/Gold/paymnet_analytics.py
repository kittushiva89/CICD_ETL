from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.getOrCreate()

def gold_payment_analytics():

    sales_fact = spark.table("ecommerce.silver.payments")

    payment_analytics = (
        sales_fact
        .groupBy("payment_type")
        .agg(
            F.countDistinct("order_id")
             .alias("total_orders"),

            F.sum("payment_value")
             .cast("decimal(18,2)")
             .alias("total_revenue"),

            F.avg("payment_value")
             .cast("decimal(18,2)")
             .alias("avg_payment"),
            F.round(F.avg("payment_installments"), 2).alias("avg_installments")

           
        )
    )

    payment_analytics \
    .write \
    .format("delta") \
    .mode("overwrite") \
    .option("overwriteSchema", "true")\
    .saveAsTable("ecommerce.gold.payment_analytics")

    return payment_analytics
