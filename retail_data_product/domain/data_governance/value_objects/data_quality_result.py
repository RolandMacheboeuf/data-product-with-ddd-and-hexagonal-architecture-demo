from dataclasses import dataclass, field
import datetime

from .data_quality_status import DataQualityStatus
from .dq_action_on_fail import DQActionOnFail
from .dq_criticity import DQCriticity


@dataclass(frozen=True)
class DataQualityResult:
    """
    Result of a data quality rule evaluation.

    This is a value object that captures the outcome of applying
    a data quality rule to a dataframe at a specific point in time.

    Attributes:
        dqr_name (str): Name of the data quality rule that was evaluated
        status (DataQualityStatus): Result status of the data quality
        action_fail (DQActionOnFail): Instructs what to do if the status is failing
        dq_criticity (DQCriticity): Informs on the data quality criticity that was evaluated
        message (str): Detailed explanation of the data quality evaluation
        evaluation_datetime (datetime.datetime): Timestamp corresponding on when the DQ was evaluated
    """

    dqr_name: str
    status: DataQualityStatus
    action_fail: DQActionOnFail
    dq_criticiy: DQCriticity
    message: str
    evaluation_datetime: datetime.datetime = field(
        default_factory=datetime.datetime.now
    )
