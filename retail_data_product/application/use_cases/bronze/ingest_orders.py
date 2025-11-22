from typing import Type

from ...ports import DataSource, DataTarget, DataFrameEngine
from ..base_etl_use_case import BaseETLUseCase

from ....domain.retail_data_domain import OrdersRaw
from ....domain.data_governance import Dataframe, Table


class IngestOrders(BaseETLUseCase):
    """
    Bronze Layer: Ingest raw order data from the E-commerce platform.

    This use case handles the ingestion of order data from into the bronze layer,
    performing critical data quality validations.
    """

    def __init__(
        self,
        orders_source: DataSource,
        orders_target: DataTarget,
        dataframe_engine: Type[DataFrameEngine],
    ):
        """
        Args:
            orders_source (DataSource): data source for the order raw data
            orders_target (DataTarget): data target where to save the raw orders table
            dataframe_engine (Type[DataFrameEngine]): data processing engine
        """
        super().__init__(orders_target, dataframe_engine)
        self._orders_source = orders_source

    def fetch_data(self) -> Dataframe:
        return self._orders_source.fetch(self._dataframe_engine)

    def get_target_table(self) -> Table:
        return OrdersRaw()
