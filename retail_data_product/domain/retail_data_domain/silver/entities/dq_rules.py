from ....data_governance import (
    DataQualityRule,
    Dataframe,
    DataQualityResult,
    DQCriticity,
    DQActionOnFail,
    DataQualityStatus,
)


class ValidPaymentStatusRule(DataQualityRule):
    """
    Validates that payment status belongs to the allowed set of values.
    """

    def __init__(self):
        super().__init__(
            dqr_id="valid_payment_status",
            criticity=DQCriticity.WARNING,
            action_on_fail=DQActionOnFail.REMOVE_ROW,
        )

    def evaluate_dataframe(self, dataframe: Dataframe) -> DataQualityResult:
        valid_statuses = {"success", "failed", "refunded"}
        if "payment_status" not in dataframe.get_column_names():
            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.FAILED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message="payment_status column not found",
            )

        # Count rows with invalid payment statuses BEFORE action
        invalid_count = dataframe.count_rows_where(
            "payment_status", "not_in", valid_statuses
        )

        if invalid_count == 0:
            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.SUCCESSED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message="All payment statuses are valid",
            )
        else:
            # REMOVE_ROW action: Remove invalid rows from dataframe
            if self.action_on_fail == DQActionOnFail.REMOVE_ROW:
                dataframe.filter_rows_by_value_in_set("payment_status", valid_statuses)

            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.FAILED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message=f"Found {invalid_count} invalid payment statuses - rows removed",
            )


class PositiveTotalAmountRule(DataQualityRule):
    """
    Validates that order amounts are positive values.
    """

    def __init__(self):
        super().__init__(
            dqr_id="positive_total_amount",
            criticity=DQCriticity.WARNING,
            action_on_fail=DQActionOnFail.REMOVE_ROW,
        )

    def evaluate_dataframe(self, dataframe: Dataframe) -> DataQualityResult:
        if "total_amount_eur" not in dataframe.get_column_names():
            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.FAILED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message="total_amount_eur column not found",
            )

        # Count rows with non-positive amounts BEFORE action
        invalid_count = dataframe.count_rows_where("total_amount_eur", "<=", 0)

        if invalid_count == 0:
            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.SUCCESSED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message="All amounts are positive",
            )
        else:
            # REMOVE_ROW action: Remove invalid rows from dataframe
            if self.action_on_fail == DQActionOnFail.REMOVE_ROW:
                dataframe.filter_rows_by_condition("total_amount_eur", ">", 0)

            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.FAILED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message=f"Found {invalid_count} non-positive amounts - rows removed",
            )


class ValidChannelRule(DataQualityRule):
    """
    Validates that marketing channel belongs to the allowed set of values.
    """

    def __init__(self):
        super().__init__(
            dqr_id="valid_channel",
            criticity=DQCriticity.WARNING,
            action_on_fail=DQActionOnFail.REMOVE_ROW,
        )

    def evaluate_dataframe(self, dataframe: Dataframe) -> DataQualityResult:
        valid_channels = {"email", "sms"}
        if "channel" not in dataframe.get_column_names():
            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.FAILED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message="channel column not found",
            )

        # Count rows with invalid channels BEFORE action
        invalid_count = dataframe.count_rows_where("channel", "not_in", valid_channels)

        if invalid_count == 0:
            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.SUCCESSED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message="All channels are valid",
            )
        else:
            # REMOVE_ROW action: Remove invalid rows from dataframe
            if self.action_on_fail == DQActionOnFail.REMOVE_ROW:
                dataframe.filter_rows_by_value_in_set("channel", valid_channels)

            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.FAILED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message=f"Found {invalid_count} invalid channels - rows removed",
            )
