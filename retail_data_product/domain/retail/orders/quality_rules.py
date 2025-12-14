from ...data_governance import (
    FieldIsNotNullRule,
    DataQualityRule,
    Dataframe,
    DataQualityResult,
    DataQualityStatus,
    DQCriticity,
    DQActionOnFail,
)


class OrderIdNotNull(FieldIsNotNullRule):
    """Check that order id is not null"""

    def __init__(self):
        super().__init__(
            dqr_id="order_id_not_null",
            criticity=DQCriticity.CRITICAL,
            action_on_fail=DQActionOnFail.ABORT_WORKFLOW,
            field_name="order_id",
        )


class PositiveTotalAmountRule(DataQualityRule):
    """Validates that order amounts are positive values."""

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
            if self.action_on_fail == DQActionOnFail.REMOVE_ROW:
                dataframe.filter_rows_by_condition("total_amount_eur", ">", 0)

            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.FAILED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message=f"Found {invalid_count} non-positive amounts - rows removed",
            )
