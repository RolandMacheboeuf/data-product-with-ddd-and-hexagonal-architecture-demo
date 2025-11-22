from ....data_governance import Dataframe, TransformationRule


class CleanPaymentStatusRule(TransformationRule):
    """
    Cleans payment_status by converting to lowercase and trimming spaces.
    """

    def __init__(self):
        self.tfr_id = "clean_payment_status"

    def apply(self, dataframe: Dataframe):
        df_backend = dataframe.get_backend_dataframe()
        df_backend.clean_string_column("payment_status")


class CleanChannelRule(TransformationRule):
    """
    Cleans marketing channel names by converting to lowercase and trimming spaces.
    """

    def __init__(self):
        self.tfr_id = "clean_channel"

    def apply(self, dataframe: Dataframe):
        df_backend = dataframe.get_backend_dataframe()
        df_backend.clean_string_column("channel")


class ConvertCurrencyRule(TransformationRule):
    """
    Converts order amounts to EUR based on provided exchange rates.
    """

    def __init__(self, exchange_rates: dict[str, float]):
        """
        Args:
            exchange_rates (dict[str, float]): currency as key (eg EUR, USD) and exchanges
            rates to EUR
        """
        self.tfr_id = "convert_currency"
        self.exchange_rates = exchange_rates

    def apply(self, dataframe: Dataframe):
        df_backend = dataframe.get_backend_dataframe()

        def convert_to_eur(df):
            return df.apply(
                lambda row: row["total_amount"]
                * self.exchange_rates.get(row["currency"], 1.0),
                axis=1,
            )

        df_backend.add_column_from_expression("total_amount_eur", convert_to_eur)


class JoinPaymentsRule(TransformationRule):
    """
    Joins order data with payment information to add payment status.
    """

    def __init__(self, payments_df: Dataframe):
        """
        Args:
            payments_df (Dataframe): dataframe with silver.payments_cleaned table data
        """
        self.tfr_id = "join_payments"
        self.payments_df = payments_df

    def apply(self, dataframe: Dataframe):
        df_backend = dataframe.get_backend_dataframe()
        payments_backend = self.payments_df.get_backend_dataframe()
        df_backend.join(payments_backend, "order_id", "order_id", "left")


class CalculateCampaignRevenueRule(TransformationRule):
    """
    Calculates total revenue per campaign by summing order amounts.
    """

    def __init__(self, orders_df: Dataframe):
        """
        Args:
            orders_df (Dataframe): dataframe with silver.orders_cleaned table data
        """
        self.tfr_id = "calculate_campaign_revenue"
        self.orders_df = orders_df

    def apply(self, dataframe: Dataframe):
        df_backend = dataframe.get_backend_dataframe()
        orders_backend = self.orders_df.get_backend_dataframe()

        # Join campaigns with orders
        df_backend.join(orders_backend, "campaign_id", "campaign_id", "left")

        # Aggregate revenue by campaign
        df_backend.group_by_and_aggregate(
            ["campaign_id", "channel", "cost", "start_date", "end_date"],
            {"total_amount_eur": "sum"},
        )
        df_backend.rename_column("total_amount_eur", "campaign_revenue")
