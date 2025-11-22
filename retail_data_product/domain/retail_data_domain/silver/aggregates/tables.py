from ....data_governance import (
    Schema,
    SchemaField,
    DataType,
    Table,
)

from ..entities import ValidPaymentStatusRule, PositiveTotalAmountRule, ValidChannelRule


class PaymentsCleaned(Table):
    """
    Cleaned payment data with standardized status values.
    - Status values normalized to lowercase
    - Whitespace removed
    - Valid statuses: success, failed, refunded
    """

    def __init__(self):
        super().__init__(
            table_name="payments_cleaned",
            data_quality_rules_to_check=[ValidPaymentStatusRule()],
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
                        description="Cleaned payment status: success, failed, or refunded",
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


class OrdersEnriched(Table):
    """
    Enriched orders with:
    - Currency conversion to EUR
    - Joined payment status
    - Positive amount validation
    - Total amount in EUR for consistent reporting
    """

    def __init__(self):
        super().__init__(
            table_name="orders_enriched",
            data_quality_rules_to_check=[PositiveTotalAmountRule()],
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


class CampaignsEnriched(Table):
    """
    Enriched campaigns with:
    - Standardized channel names (lowercase, no spaces)
    - Calculated revenue per campaign from orders
    - Valid channels: email, sms
    """

    def __init__(self):
        super().__init__(
            table_name="campaigns_enriched",
            data_quality_rules_to_check=[ValidChannelRule()],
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
                        description="Cleaned marketing channel: email or sms",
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
                    SchemaField(
                        name="campaign_revenue",
                        data_type=DataType.DOUBLE,
                        description="Total revenue generated by this campaign (sum of order amounts)",
                    ),
                ),
            ),
            primary_key=("campaign_id",),
        )
