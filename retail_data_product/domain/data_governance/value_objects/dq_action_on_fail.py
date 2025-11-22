from enum import Enum


class DQActionOnFail(Enum):
    """
    Action to take when a data quality rule fails.
    """

    ABORT_WORKFLOW = "abort_worklow"
    REMOVE_ROW = "remove_row"
    FLAG = "flag"
    LOG = "log"
