from enum import Enum


class DQCriticity(Enum):
    """
    Criticality level of a data quality rule.
    """

    WARNING = "warning"
    CRITICAL = "critical"
