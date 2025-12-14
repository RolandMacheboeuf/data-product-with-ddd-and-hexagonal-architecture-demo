from ...data_governance import (
    TableDefinition,
    Schema,
    SchemaField,
    DataType,
)


ORDERS_RAW = TableDefinition(
    name="orders_raw",
    description="Raw orders from E-commerce platform.",
    schema=Schema(
        fields=(
            SchemaField(
                name="order_id",
                data_type=DataType.STRING,
                description="Unique identifier for the order",
            ),
            SchemaField(
                name="order_date",
                data_type=DataType.DATE,
                description="Date when the order was placed",
            ),
            SchemaField(
                name="customer_id",
                data_type=DataType.STRING,
                description="Customer who placed the order",
            ),
            SchemaField(
                name="total_amount",
                data_type=DataType.DOUBLE,
                description="Total order amount in original currency",
            ),
            SchemaField(
                name="currency",
                data_type=DataType.STRING,
                description="Currency code (USD, EUR, etc.)",
            ),
            SchemaField(
                name="campaign_id",
                data_type=DataType.STRING,
                description="Marketing campaign that led to this order",
            ),
        ),
    ),
    primary_key=("order_id",),
)


ORDERS_ENRICHED = TableDefinition(
    name="orders_enriched",
    description="""
    Enriched orders with:
    - Currency conversion to EUR
    - Joined payment status
    - Positive amount validation
    """,
    schema=Schema(
        fields=(
            SchemaField(
                name="order_id",
                data_type=DataType.STRING,
                description="Unique identifier for the order",
            ),
            SchemaField(
                name="order_date",
                data_type=DataType.DATE,
                description="Date when the order was placed",
            ),
            SchemaField(
                name="customer_id",
                data_type=DataType.STRING,
                description="Customer who placed the order",
            ),
            SchemaField(
                name="total_amount_eur",
                data_type=DataType.DOUBLE,
                description="Total order amount converted to EUR",
            ),
            SchemaField(
                name="campaign_id",
                data_type=DataType.STRING,
                description="Marketing campaign that led to this order",
            ),
            SchemaField(
                name="payment_status",
                data_type=DataType.STRING,
                description="Payment status from joined payments table",
            ),
        ),
    ),
    primary_key=("order_id",),
)
