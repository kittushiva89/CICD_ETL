
column_types = {
    "order_items": {
        "order_item_id": "int",
        "shipping_limit_date": "date",
        "price": "decimal(10,2)",
        "freight_value": "decimal(10,2)",
        "_ingestion_timestamp": "timestamp"
    },

    "payments": {
        "payment_sequential": "int",
        "payment_installments": "int",
        "payment_value": "decimal(10,2)",
        "_ingestion_timestamp": "timestamp"
    },

    "reviews": {
        "review_score": "int",
        "review_creation_date": "date",
        "review_answer_timestamp": "timestamp",
        "_ingestion_timestamp": "timestamp"
    },

    "orders": {
        "order_purchase_timestamp": "timestamp",
        "order_approved_at": "date",
        "order_delivered_carrier_date": "date",
        "order_delivered_customer_date": "date",
        "order_estimated_delivery_date": "date",
        "_ingestion_timestamp":"timestamp"
    },

    "products": {
        "product_name_lenght": "int",
        "product_description_lenght": "int",
        "product_photos_qty": "int",
        "product_weight_g": "int",
        "product_length_cm": "int",
        "product_height_cm": "int",
        "product_width_cm": "int",
        "_ingestion_timestamp": "timestamp"
    },
    "customers":{
        "_ingestion_timestamp":"timestamp"
    },
    "sellers":{
        "_ingestion_timestamp":"timestamp"
    }
}
