from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder \
    .appName("SalesFactETL") \
    .getOrCreate()


def build_sales_fact():

    orders_df = spark.table("ecommerce.silver.orders")

    customers_df = spark.table("ecommerce.silver.customers")

    payments_df = spark.table("ecommerce.silver.payments")

    products_df = spark.table("ecommerce.silver.products")

    sellers_df = spark.table("ecommerce.silver.sellers")

    order_items_df = spark.table("ecommerce.silver.order_items")

    reviews_df = spark.table("ecommerce.silver.reviews")

    sales_fact_df = (
        orders_df.alias("o")

        .join(
            customers_df.alias("c"),
            F.col("o.customer_id") == F.col("c.customer_id"),
            "left"
        )

        .join(
            payments_df.alias("p"),
            F.col("o.order_id") == F.col("p.order_id"),
            "left"
        )

        .join(
            order_items_df.alias("oi"),
            F.col("o.order_id") == F.col("oi.order_id"),
            "left"
        )

        .join(
            products_df.alias("pr"),
            F.col("oi.product_id") == F.col("pr.product_id"),
            "left"
        )

        .join(
            sellers_df.alias("s"),
            F.col("oi.seller_id") == F.col("s.seller_id"),
            "left"
        )

        .join(
            reviews_df.alias("r"),
            F.col("o.order_id") == F.col("r.order_id"),
            "left"
        )

        .select(
            F.col("o.order_id"),
            F.col("o.customer_id"),
            F.col("c.customer_state"),
            F.col("s.seller_state"),
            F.col("oi.product_id"),
            F.col("oi.seller_id"),
            F.col("r.review_id"),

            F.to_date(
                F.col("o.order_purchase_timestamp")
            ).alias("order_date"),

            F.col("p.payment_type"),

            F.col("p.payment_installments"),

            F.col(
                "pr.product_category_name_english"
            ).alias("product_category"),

            F.col("r.review_score"),

            F.lit(1)
             .cast("bigint")
             .alias("quantity"),

            F.col("oi.price")
             .cast("decimal(18,2)")
             .alias("price"),

            F.col("oi.freight_value")
             .cast("decimal(18,2)")
             .alias("freight"),

            F.col("p.payment_value")
             .cast("decimal(18,2)")
             .alias("payment_value"),

            F.datediff(
                F.col("o.order_delivered_customer_date"),
                F.col("o.order_purchase_timestamp")
            ).alias("delivery_days")
        )
    )

    return sales_fact_df


def write_sales_fact():
    build_sales_fact().write \
        .format("delta") \
        .mode("overwrite") \
        .option("overwriteSchema", "true")\
        .saveAsTable("ecommerce.silver.sales_fact")



    