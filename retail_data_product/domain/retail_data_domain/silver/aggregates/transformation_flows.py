from ....data_governance import Dataframe, TransformationFlow

from ..entities import (
    CleanPaymentStatusRule,
    CleanChannelRule,
    ConvertCurrencyRule,
    JoinPaymentsRule,
    CalculateCampaignRevenueRule,
)


class CleanPaymentsTfFlow(TransformationFlow):
    """
    Transformation flow for cleaning payment data.

    Steps:
    1. Clean payment_status (lowercase, trim)
    """

    def __init__(self):
        super().__init__(
            transformation_flow_name="clean_payments",
            ordered_transformation_rule=[CleanPaymentStatusRule()],
            origin="bronze.payments_raw",
            target="silver.payments_cleaned",
        )


class EnrichOrdersTfFlow(TransformationFlow):
    """
    Transformation flow for enriching orders with currency conversion and payment data.

    Steps:
    1. Convert currency to EUR
    2. Join with payment information

    Args:
        exchange_rates: Dictionary mapping currency codes to EUR exchange rates
        payments_df: Dataframe containing payment information
    """

    def __init__(self, exchange_rates: dict, payments_df: Dataframe):
        super().__init__(
            transformation_flow_name="enrich_orders",
            ordered_transformation_rule=[
                ConvertCurrencyRule(exchange_rates),
                JoinPaymentsRule(payments_df),
            ],
            origin="bronze.orders_raw|silver.payments_cleaned",
            target="silver.orders_enriched",
        )


class EnrichCampaignsTfFlow(TransformationFlow):
    """
    Transformation flow for enriching campaigns with revenue calculation.

    Steps:
    1. Clean channel names (lowercase, trim)
    2. Calculate campaign revenue from orders

    Args:
        orders_df: Dataframe containing enriched order information
    """

    def __init__(self, orders_df: Dataframe):
        super().__init__(
            transformation_flow_name="enrich_campaigns",
            ordered_transformation_rule=[
                CleanChannelRule(),
                CalculateCampaignRevenueRule(orders_df),
            ],
            origin="bronze.campaigns_raw|silver.orders_enriched",
            target="silver.campaigns_enriched",
        )
