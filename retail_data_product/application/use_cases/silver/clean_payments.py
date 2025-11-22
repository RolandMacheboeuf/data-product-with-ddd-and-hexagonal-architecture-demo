from typing import Type, Optional

from ...ports import DataSource, DataTarget, DataFrameEngine
from ..base_etl_use_case import BaseETLUseCase

from ....domain.retail_data_domain import PaymentsCleaned, CleanPaymentsTfFlow
from ....domain.data_governance import Dataframe, Table, TransformationFlow


class CleanPayments(BaseETLUseCase):
    """
    Silver Layer: Clean payment data by standardizing and removing invalid records.

    This use case transforms raw payment data into cleaned data by:
    - Cleaning payment status and channel fields
    - Validating payment statuses and channels
    - Removing invalid records (REMOVE_ROW action)
    """

    def __init__(
        self,
        payments_raw_source: DataSource,
        payments_cleaned_target: DataTarget,
        dataframe_engine: Type[DataFrameEngine],
    ):
        """
        Args:
            payments_raw_source (DataSource): bronze.payments_raw table
            payments_cleaned_target (DataTarget): silver.payments_cleaned table
            dataframe_engine (Type[DataFrameEngine]): data processing engine
        """
        super().__init__(payments_cleaned_target, dataframe_engine)
        self._payments_raw_source = payments_raw_source

    def fetch_data(self) -> Dataframe:
        return self._payments_raw_source.fetch(self._dataframe_engine)

    def get_transformation_flow(self) -> Optional[TransformationFlow]:
        return CleanPaymentsTfFlow()

    def get_target_table(self) -> Table:
        return PaymentsCleaned()
