from dataclasses import dataclass
from ...data_governance import Dataframe


@dataclass
class ConvertCurrencyRule:
    """Converts order amounts to EUR based on provided exchange rates."""

    exchange_rates: dict[str, float]
    tfr_id: str = "convert_currency"

    def apply(self, dataframe: Dataframe) -> None:
        df_backend = dataframe.get_backend_dataframe()

        def convert_to_eur(df):
            return df.apply(
                lambda row: row["total_amount"]
                * self.exchange_rates.get(row["currency"], 1.0),
                axis=1,
            )

        df_backend.add_column_from_expression("total_amount_eur", convert_to_eur)


@dataclass
class JoinPaymentsRule:
    """Joins order data with payment information."""

    payments_df: Dataframe
    tfr_id: str = "join_payments"

    def apply(self, dataframe: Dataframe) -> None:
        df_backend = dataframe.get_backend_dataframe()
        payments_backend = self.payments_df.get_backend_dataframe()
        df_backend.join(payments_backend, "order_id", "order_id", "left")
