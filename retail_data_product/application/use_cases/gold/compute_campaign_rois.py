from typing import Type, Optional

from ...ports import DataSource, DataTarget, DataFrameEngine
from ..base_etl_use_case import BaseETLUseCase

from ....domain.retail_data_domain import CampaignROIs, CalculateROITfFlow
from ....domain.data_governance import Dataframe, Table, TransformationFlow


class ComputeCampaignROIs(BaseETLUseCase):
    """
    Gold Layer: Calculate Return on Investment (ROI) for marketing campaigns.

    This use case computes campaign ROI metrics and validates that values
    are within reasonable bounds (flagging outliers for review).
    """

    def __init__(
        self,
        campaigns_enriched_source: DataSource,
        campaign_rois_target: DataTarget,
        dataframe_engine: Type[DataFrameEngine],
    ):
        """
        Args:
            campaigns_enriched_source (DataSource): silver.campaign_enriched table
            campaign_rois_target (DataTarget): gold.campaign_rois table
            dataframe_engine (Type[DataFrameEngine]): data processing engine
        """
        super().__init__(campaign_rois_target, dataframe_engine)
        self._campaigns_enriched_source = campaigns_enriched_source

    def fetch_data(self) -> Dataframe:
        return self._campaigns_enriched_source.fetch(self._dataframe_engine)

    def get_transformation_flow(self) -> Optional[TransformationFlow]:
        return CalculateROITfFlow()

    def get_target_table(self) -> Table:
        return CampaignROIs()
