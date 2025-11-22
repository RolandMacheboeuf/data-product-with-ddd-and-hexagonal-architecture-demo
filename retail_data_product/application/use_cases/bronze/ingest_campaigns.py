from typing import Type

from ...ports import DataSource, DataTarget, DataFrameEngine
from ..base_etl_use_case import BaseETLUseCase

from ....domain.retail_data_domain import CampaignsRaw
from ....domain.data_governance import Dataframe, Table


class IngestCampaigns(BaseETLUseCase):
    """
    Bronze Layer: Ingest raw campaign data from external source.

    This use case handles the ingestion of marketing campaign data into
    the bronze layer, performing critical data quality validations.
    """

    def __init__(
        self,
        campaigns_source: DataSource,
        campaigns_target: DataTarget,
        dataframe_engine: Type[DataFrameEngine],
    ):
        """
        Args:
            campaigns_source (DataSource): data source for the campaign raw data
            campaigns_target (DataTarget): data target where to save the raw campaigns table
            dataframe_engine (Type[DataFrameEngine]): data processing engine
        """
        super().__init__(campaigns_target, dataframe_engine)
        self._campaigns_source = campaigns_source

    def fetch_data(self) -> Dataframe:
        return self._campaigns_source.fetch(self._dataframe_engine)

    def get_target_table(self) -> Table:
        return CampaignsRaw()
