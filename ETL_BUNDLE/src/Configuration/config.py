Raw_path="/Volumes/ecommerce/raw/landing"
Bronze_path="ecommerce.bronze"
Silver_path="ecommerce.silver"
Gold_path="ecommerce.gold"
Tables = {
    "customers",
    "seller",
    "order_review",
    "products",
    "product_category_translation",
    "orders",
    "order_payments",
    "order_items",
}

DQ_RULES = {

    "customers": {

        "pk": "customer_id",

        "not_null": [
            "customer_id",
            "customer_name",
            "customer_city",
            "customer_state",
            "customer_zip_code_prefix"
        ],

        "regex": {
            "customer_name": "^[A-Za-z ]+$",
            "customer_city": "^[A-Za-z ]+$",
            "customer_state": "^[A-Z]{2}$",
            "customer_zip_code_prefix": r"^[0-9]{6}$",
            "customer_name": "^[A-Za-z ]+$"

        },

        "length": {
            "customer_name": [4, None],
            "customer_state": [2, 2]
        },
        "allowed_values": {
            "customer_state": [
                "AP","AR","AS","BR","CG","GA","GJ","HR","HP",
                "JH","KA","KL","MP","MH","MN","ML","MZ","NL",
                "OD","PB","RJ","SK","TN","TG","TR","UP",
                "UK","WB","DL","PY"
            ]
        }
    },

    "sellers": {

        "pk": "seller_id",

        "not_null": [
            "seller_id",
            "seller_name",
            "seller_city",
            "seller_state",
            "seller_zip_code_prefix"
        ],

        "regex": {
            "seller_name": "^[A-Za-z ]+$",
            "seller_state": "^[A-Z]{2}$"
        },

        "length": {
            "seller_name": [4, None],
            "seller_state": [2, 2]
        },

        "allowed_values": {
            "seller_state": [
                "AP","AR","AS","BR","CG","GA","GJ","HR","HP",
                "JH","KA","KL","MP","MH","MN","ML","MZ","NL",
                "OD","PB","RJ","SK","TN","TG","TR","UP",
                "UK","WB","DL","PY"
            ]
        }
    },

    "reviews": {

        "pk": "review_id",

        "not_null": [
            "review_id",
            "order_id",
            "review_creation_date",
            "review_answer_timestamp"
        ],

        "regex": {
            "review_id":
                "^(?=.*[A-Za-z])(?=.*[0-9])[A-Za-z0-9]+$",

            "order_id":
                "^(?=.*[A-Za-z])(?=.*[0-9])[A-Za-z0-9]+$"
        },

        "allowed_values": {
            "review_score": [1,2,3,4,5]
        }
    },

    "products": {

        "pk": "product_id",

        "not_null": [
            "product_id",
            "product_name_lenght",
            "product_description_lenght",
            "product_photos_qty",
            "product_width_cm"
        ],

        "regex": {
            "product_id": "^[a-f0-9]{32}$",
            "product_category_name":
                "^[a-zA-Z0-9_]+$"
        },

        "gt": {
            "product_name_lenght": 0,
            "product_description_lenght": 0,
            "product_photos_qty": 0,
            "product_weight_g": 0,
            "product_length_cm": 0,
            "product_height_cm": 0,
            "product_width_cm": 0
        }
    },

    "orders": {

        "pk": "order_id",

        "not_null": [
            "customer_id",
            "order_id",
            "order_status",
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date"
        ],

        "regex": {
            "order_id":
                "^(?=.*[A-Za-z])(?=.*[0-9])[A-Za-z0-9]+$",

            "customer_id":
                "^(?=.*[A-Za-z])(?=.*[0-9])[A-Za-z0-9]+$"
        },
        "allowed_values": {
            "order_status": [
                "created","approved","invoiced", "processing","shipped","delivered","unavailable","canceled"
            ]
        },


        "timestamp": [
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date"
        ]
    },

    "payments": {

        "pk": "order_id",

        "not_null": [
            "order_id",
            "payment_type"
        ],

        "regex": {
            "order_id":
                "^(?=.*[A-Za-z])(?=.*[0-9])[A-Za-z0-9]+$"
        },

        "gt": {
            "payment_sequential": 0,
            "payment_installments": 0,
            "payment_value": 0
        },

        "between": {
            "payment_installments": [1, 12]
        },

        "lte": {
            "payment_value": 10000
        },

        "allowed_values": {
            "payment_type": [
                "credit_card",
                "boleto",
                "voucher",
                "cash",
                "debit_card"
            ]
        }
    },

    "order_items": {

        "pk": "order_id",

        "not_null": [
            "order_id",
            "shipping_limit_date"
        ],

        "regex": {
            "order_id":
                "^(?=.*[A-Za-z])(?=.*[0-9])[A-Za-z0-9]+$",

            "product_id":
                "^(?=.*[A-Za-z])(?=.*[0-9])[A-Za-z0-9]+$",

            "seller_id":
                "^(?=.*[A-Za-z])(?=.*[0-9])[A-Za-z0-9]+$"
        },

        "gt": {
            "price": 0,
            "freight_value": 0
        },

        "lte": {
            "price": 10000,
            "freight_value": 1000
        }
    }
}