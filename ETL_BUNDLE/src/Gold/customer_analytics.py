from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.getOrCreate()

def gold_customer_analytics():

    sales_fact = spark.table("ecommerce.silver.sales_fact")

    customer_analytics = (
        sales_fact
        .groupBy("customer_id")
        .agg(
            F.first("customer_state").alias("customer_state"),
            F.countDistinct("order_id").alias("total_orders"),

            F.sum("payment_value")
             .cast("decimal(18,2)")
             .alias("total_spent"),

            F.avg("payment_value")
             .cast("decimal(18,2)")
             .alias("avg_paymnet_value"),

            F.countDistinct("product_id")
             .alias("products_purchased"),

            F.avg("review_score")
             .alias("avg_review_score"),

            F.avg("delivery_days")
             .alias("avg_delivery_days"),

            F.min("order_date").alias("order_date"),

            F.max("order_date")
             .alias("last_purchase_date")
        )
    )

    customer_analytics \
    .write \
    .format("delta") \
    .mode("overwrite") \
    .option("overwriteSchema", "true")\
    .saveAsTable("ecommerce.gold.customer_analytics")

    return customer_analytics
