from ....data_governance import TransformationFlow
from ..entities import CalculateROIRule, AggregateDailySalesRule, FillMissingDatesRule


class CalculateROITfFlow(TransformationFlow):
    """
    Transformation flow for calculating campaign ROI.

    Steps:
    1. Calculate ROI: (Revenue - Cost) / Cost
    """

    def __init__(self):
        super().__init__(
            transformation_flow_name="compute_campaign_rois",
            ordered_transformation_rule=[CalculateROIRule()],
            origin="silver.campaigns_enriched",
            target="gold.campaign_rois",
        )


class ComputeDailyGrossSalesTfFlow(TransformationFlow):
    """
    Transformation flow for computing daily gross sales with aggregation and gap filling.

    Steps:
    1. Aggregate sales by day (total, count, average)
    2. Fill missing dates with zero values
    """

    def __init__(self):
        super().__init__(
            transformation_flow_name="compute_daily_gross_sales",
            ordered_transformation_rule=[
                AggregateDailySalesRule(),
                FillMissingDatesRule(),
            ],
            origin="silver.orders_enriched",
            target="gold.daily_gross_sales",
        )
