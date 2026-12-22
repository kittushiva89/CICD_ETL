
import sys 
PROJECT_ROOT = "/Workspace/Users/shivaskrishna.jali@tcs.com"

sys.path.append(PROJECT_ROOT)

from Configuration.schema_config import column_types
from Configuration.config import DQ_RULES
from Silver.casting import apply_casts as cast_columns
from Silver.dq_validator import validate
from Silver.deduplication import remove_duplicates
from Silver.product_category_join import product_category_join
from Silver.trimming import clean_string_columns




BRONZE_TABLES = {
    "customers": "customers",
    "sellers": "seller",
    "reviews": "order_review",
    "products": "products",
    "orders": "orders",
    "payments": "order_payments",
    "order_items": "order_items",
}


def run_silver(spark):

    for table_name, rules in DQ_RULES.items():

        bronze_table = BRONZE_TABLES[table_name]

        df = spark.read.table(
            f"ecommerce.bronze.{bronze_table}"
        )

      
        df = df.withColumnRenamed(
            "ingestion_timestamp",
            "_ingestion_timestamp"
        )
        df=clean_string_columns(df)

      
        df = cast_columns(
            df,
            table_name,
            column_types
        )

      
        valid_df, invalid_df = validate(
            df,
            rules
        )

        valid_df = remove_duplicates(
            valid_df,
            rules["pk"],
            "_ingestion_timestamp"
        )
        if table_name == "products":
            valid_df = product_category_join(
                spark,
                valid_df
            )

        # Silver
        valid_df.write \
            .format("delta")\
            .mode("overwrite") \
            .saveAsTable(f"ecommerce.silver.{table_name}")
            
              
            

        # Quarantine
        invalid_df.write \
            .format("delta")\
            .mode("overwrite") \
            .saveAsTable(f"ecommerce.quarinte.{table_name}")

            
               
            