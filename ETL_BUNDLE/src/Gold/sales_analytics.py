from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.getOrCreate()

def gold_sales_analytics():

    sales_fact = spark.table("ecommerce.silver.sales_fact")

    sales_analytics = (
        sales_fact
        .groupBy(
            "order_date",
            "product_category"
        )
        .agg(
            F.countDistinct("order_id")
              .alias("total_orders"),

            F.countDistinct("customer_id")
              .alias("total_customers"),

         

            F.sum("payment_value")
             .cast("decimal(18,2)")
             .alias("revenue"),
            
            F.sum("quantity")
             .alias("units_sold"),

            F.avg("price")
             .cast("decimal(18,2)")
             .alias("avg_selling_price"),

            F.round(F.avg("review_score"),2)
             .alias("avg_review_score")
        )
    )

    sales_analytics \
    .write \
    .format("delta") \
    .mode("overwrite") \
    .option("overwriteSchema", "true") \
    .saveAsTable("ecommerce.gold.sales_analytics")

    return sales_analytics
