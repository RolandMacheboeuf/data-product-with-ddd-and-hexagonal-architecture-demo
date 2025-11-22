from typing import Type

from ...ports import DataSource, DataTarget, DataFrameEngine
from ..base_etl_use_case import BaseETLUseCase

from ....domain.retail_data_domain import PaymentsRaw
from ....domain.data_governance import Dataframe, Table


class IngestPayments(BaseETLUseCase):
    """
    Bronze Layer: Ingest raw payment data from external source.

    This use case handles the ingestion of payment data into the bronze layer,
    performing critical data quality validations (payment_id not null).
    """

    def __init__(
        self,
        payments_source: DataSource,
        payments_target: DataTarget,
        dataframe_engine: Type[DataFrameEngine],
    ):
        """
        Args:
            payments_source (DataSource): source of the payment raw data
            payments_target (DataTarget): target where to save the bronze payment raw data
            dataframe_engine (Type[DataFrameEngine]): data processing engine
        """
        super().__init__(payments_target, dataframe_engine)
        self._payments_source = payments_source

    def fetch_data(self) -> Dataframe:
        return self._payments_source.fetch(self._dataframe_engine)

    def get_target_table(self) -> Table:
        return PaymentsRaw()
