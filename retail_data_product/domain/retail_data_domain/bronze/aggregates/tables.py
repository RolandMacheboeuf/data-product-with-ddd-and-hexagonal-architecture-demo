from ....data_governance import Table, Schema, SchemaField, DataType
from ..entities import OrderIdNotNullRule, PaymentIdNotNullRule, CampaignIdNotNullRule


class OrdersRaw(Table):
    """
    Raw orders from E-commerce platform.
    """

    def __init__(self):
        super().__init__(
            table_name="orders_raw",
            data_quality_rules_to_check=[OrderIdNotNullRule()],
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


class PaymentsRaw(Table):
    """
    Raw payments from Payment Gateway.
    """

    def __init__(self):
        super().__init__(
            table_name="payments_raw",
            data_quality_rules_to_check=[PaymentIdNotNullRule()],
            schema=Schema(
                fields=(
                    SchemaField(
                        name="payment_id",
                        data_type=DataType.STRING,
                        description="Unique payment transaction identifier",
                    ),
                    SchemaField(
                        name="order_id",
                        data_type=DataType.STRING,
                        description="Order associated with this payment",
                    ),
                    SchemaField(
                        name="payment_status",
                        data_type=DataType.STRING,
                        description="Payment status (success, failed, pending, refunded)",
                    ),
                    SchemaField(
                        name="payment_date",
                        data_type=DataType.DATETIME,
                        description="When the payment was processed",
                    ),
                ),
            ),
            primary_key=("payment_id",),
        )


class CampaignsRaw(Table):
    """
    Raw marketing campaigns from CRM system.
    """

    def __init__(self):
        super().__init__(
            table_name="campaigns_raw",
            data_quality_rules_to_check=[CampaignIdNotNullRule()],
            schema=Schema(
                fields=(
                    SchemaField(
                        name="campaign_id",
                        data_type=DataType.STRING,
                        description="Unique campaign identifier",
                    ),
                    SchemaField(
                        name="channel",
                        data_type=DataType.STRING,
                        description="Marketing channel (email, sms)",
                    ),
                    SchemaField(
                        name="cost",
                        data_type=DataType.DOUBLE,
                        description="Total campaign cost",
                    ),
                    SchemaField(
                        name="start_date",
                        data_type=DataType.DATE,
                        description="Campaign start date",
                    ),
                    SchemaField(
                        name="end_date",
                        data_type=DataType.DATE,
                        description="Campaign end date",
                    ),
                ),
            ),
            primary_key=("campaign_id",),
        )
