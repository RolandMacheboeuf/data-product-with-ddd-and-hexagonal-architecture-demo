from ....data_governance import TransformationRule, Dataframe, DataType


class CalculateROIRule(TransformationRule):
    """
    Calculates marketing ROI using formula: (Revenue - Cost) / Cost.
    """

    def __init__(self):
        self.tfr_id = "calculate_roi"

    def apply(self, dataframe: Dataframe):
        """
        Calculate ROI: (Revenue - Cost) / Cost
        """
        df_backend = dataframe.get_backend_dataframe()

        def calculate_roi(df):
            return (df["campaign_revenue"] - df["cost"]) / df["cost"]

        df_backend.add_column_from_expression("roi", calculate_roi)


class AggregateDailySalesRule(TransformationRule):
    """
    Aggregates sales data by day, calculating:
    - Total sales
    - Order count
    - Average order value
    """

    def __init__(self):
        self.tfr_id = "aggregate_daily_sales"

    def apply(self, dataframe: Dataframe):
        """
        Aggregate sales by day with average order value
        """
        df_backend = dataframe.get_backend_dataframe()

        # Convert order_date to date type
        df_backend.convert_column_type("order_date", DataType.DATETIME)

        # Group by date and aggregate
        df_backend.group_by_and_aggregate(
            ["order_date"], {"total_amount_eur": "sum", "order_id": "count"}
        )

        # Rename columns
        df_backend.rename_column("order_date", "date")
        df_backend.rename_column("total_amount_eur", "total_sales")
        df_backend.rename_column("order_id", "order_count")

        # Calculate average order value
        def calc_avg(df):
            return df["total_sales"] / df["order_count"]

        df_backend.add_column_from_expression("avg_order_value", calc_avg)


class FillMissingDatesRule(TransformationRule):
    """
    Fills missing dates in time series with zero values.
    """

    def __init__(self):
        self.tfr_id = "fill_missing_dates"

    def apply(self, dataframe: Dataframe):
        """
        Fill missing dates with 0 values
        """
        df_backend = dataframe.get_backend_dataframe()
        df_backend.fill_missing_dates(
            "date", {"total_sales": 0, "order_count": 0, "avg_order_value": 0}
        )
