from abc import abstractmethod
from dataclasses import dataclass

from ..value_objects import (
    DataQualityStatus,
    DQCriticity,
    DQActionOnFail,
    DataQualityResult,
)
from .dataframe import Dataframe


@dataclass
class DataQualityRule:
    """
    Entity representing a data quality rule with unique identity.

    Each rule has a unique ID and defines how to evaluate data quality
    on a dataframe.

    Attributes:
        dqr_id (str): Unique identifier for the data quality rule
        criticity (DqCriticity): Criticity of this data quality rule
        action_on_fail (DQActionOnFail): Instructs what to do if this DQ rule were to fail
    """

    dqr_id: str
    criticity: DQCriticity
    action_on_fail: DQActionOnFail

    @abstractmethod
    def evaluate_dataframe(self, dataframe: Dataframe) -> DataQualityResult:
        """
        Evaluate the dataframe and return the associated data quality result.

        Args:
            dataframe: The dataframe to evaluate

        Returns:
            DataQualityResult: The result of the evaluation
        """


@dataclass
class FieldIsNotNullRule(DataQualityRule):
    """
    Ensures that every field element has a non-null value.

    Attributes:
        field_name (str): Field name to inspect
    """

    field_name: str

    def evaluate_dataframe(self, dataframe: Dataframe) -> DataQualityResult:
        if self.field_name not in dataframe.get_column_names():
            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.FAILED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message=f"{self.field_name} was not an existing field",
            )
        elif not dataframe.colums_contains("order_id", None):
            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.SUCCESSED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message=f"{self.field_name} has no NULL values",
            )
        else:
            return DataQualityResult(
                dqr_name=self.dqr_id,
                status=DataQualityStatus.FAILED,
                action_fail=self.action_on_fail,
                dq_criticiy=self.criticity,
                message=f"{self.field_name} has at least one NULL value",
            )
