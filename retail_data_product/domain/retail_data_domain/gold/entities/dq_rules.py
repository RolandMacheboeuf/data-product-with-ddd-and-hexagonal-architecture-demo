from ....data_governance import (
    DataQualityRule,
    Dataframe,
    DataQualityResult,
    DQCriticity,
    DQActionOnFail,
    DataQualityStatus,
)


class ROIValueBoundsRule(DataQualityRule):
    """
    Validates that ROI values are within reasonable bounds to detect outliers.
    """

    def __init__(self):
        super().__init__(
            dqr_id="roi_value_bounds",
            criticity=DQCriticity.WARNING,
            action_on_fail=DQActionOnFail.FLAG,
        )

    def evaluate_dataframe(self, dataframe: Dataframe) -> DataQualityResult:
        if "roi" not in dataframe.get_column_names():
            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.FAILED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message="roi column not found",
            )

        # Count rows with ROI values outside bounds [-10, 10]
        below_bounds = dataframe.count_rows_where("roi", "<", -10)
        above_bounds = dataframe.count_rows_where("roi", ">", 10)
        out_of_bounds = below_bounds + above_bounds

        if out_of_bounds == 0:
            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.SUCCESSED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message="All ROI values are within bounds",
            )
        else:
            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.FAILED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message=f"Found {out_of_bounds} ROI values outside bounds [-10, 10]",
            )


class AvailableDataRule(DataQualityRule):
    """
    Validates that sufficient historical data is available (at least 1 year from current date).
    """

    def __init__(self):
        super().__init__(
            dqr_id="available_data",
            criticity=DQCriticity.WARNING,
            action_on_fail=DQActionOnFail.LOG,
        )

    def evaluate_dataframe(self, dataframe: Dataframe) -> DataQualityResult:
        if "date" not in dataframe.get_column_names():
            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.FAILED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message="date column not found",
            )

        # Check if dataframe is empty
        total_rows = dataframe.count_rows()
        if total_rows == 0:
            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.FAILED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message="No data available",
            )

        # Get min and max dates from date column
        from datetime import datetime

        min_date, max_date = dataframe.get_min_max_values("date")

        # Convert to datetime.date if needed
        if isinstance(min_date, str):
            min_date = datetime.fromisoformat(min_date.replace("Z", "+00:00")).date()
        if isinstance(max_date, str):
            max_date = datetime.fromisoformat(max_date.replace("Z", "+00:00")).date()

        date_range_days = (max_date - min_date).days

        # Check if we have at least 365 days of historical data
        # Note: 364 days span = 365 days of data (first day counts)
        if date_range_days >= 364:
            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.SUCCESSED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message=f"Data spans {date_range_days + 1} days from {min_date} to {max_date} (>= 365 days)",
            )
        else:
            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.FAILED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message=f"Data spans only {date_range_days + 1} days from {min_date} to {max_date} (< 365 days)",
            )
