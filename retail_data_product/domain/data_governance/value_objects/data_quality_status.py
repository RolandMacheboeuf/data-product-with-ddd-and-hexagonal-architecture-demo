from enum import Enum


class DataQualityStatus(Enum):
    """
    Status of a data quality evaluation.
    """

    FAILED = 0
    SUCCESSED = 1
