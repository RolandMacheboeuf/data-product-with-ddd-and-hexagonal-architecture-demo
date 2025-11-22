from typing import Type, Optional

from ...ports import DataSource, DataTarget, DataFrameEngine
from ..base_etl_use_case import BaseETLUseCase

from ....domain.retail_data_domain import DailyGrossSales, ComputeDailyGrossSalesTfFlow
from ....domain.data_governance import Dataframe, Table, TransformationFlow


class ComputeDailyGrossSales(BaseETLUseCase):
    """
    Gold Layer: Compute daily gross sales aggregates.

    This use case aggregates order data by day to produce daily sales metrics
    and validates that sufficient historical data is available.
    """

    def __init__(
        self,
        orders_enriched_source: DataSource,
        daily_gross_sales_target: DataTarget,
        dataframe_engine: Type[DataFrameEngine],
    ):
        """
        Args:
            orders_enriched_source (DataSource): silver.orders_enriched table
            daily_gross_sales_target (DataTarget): gold.daily_gross_sales table
            dataframe_engine (Type[DataFrameEngine]): data processing engine
        """
        super().__init__(daily_gross_sales_target, dataframe_engine)
        self._orders_enriched_source = orders_enriched_source

    def fetch_data(self) -> Dataframe:
        return self._orders_enriched_source.fetch(self._dataframe_engine)

    def get_transformation_flow(self) -> Optional[TransformationFlow]:
        return ComputeDailyGrossSalesTfFlow()

    def get_target_table(self) -> Table:
        return DailyGrossSales()
