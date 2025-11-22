from abc import ABC, abstractmethod
from typing import Type, Optional

from ..ports import DataTarget, DataFrameEngine

from ...domain.data_governance import Dataframe, Table, TransformationFlow


class BaseETLUseCase(ABC):
    """
    Base class for ETL use cases following the Template Method pattern.

    This class provides the common orchestration for:
    1. Fetching data from source(s)
    2. Applying transformations (optional)
    3. Validating data quality
    4. Writing to target

    Concrete use cases implement the abstract methods to define their specific
    business logic while reusing the common workflow.
    """

    def __init__(
        self,
        data_target: DataTarget,
        dataframe_engine: Type[DataFrameEngine],
    ):
        self._data_target = data_target
        self._dataframe_engine = dataframe_engine

    @abstractmethod
    def fetch_data(self) -> Dataframe:
        """
        Fetch data from source(s).

        Override this method to define how to fetch data for this specific use case.
        Can involve fetching from single or multiple sources.

        Returns:
            Dataframe with the fetched data
        """

    @abstractmethod
    def get_target_table(self) -> Table:
        """
        Get the target table definition (domain aggregate).

        Returns:
            The Table aggregate that defines the target schema and DQ rules
        """

    def get_transformation_flow(self) -> Optional[TransformationFlow]:
        """
        Get the transformation flow to apply (if any).

        Override this method if transformations are needed.
        Default implementation returns None (no transformations).

        Returns:
            TransformationFlow to apply, or None if no transformations needed
        """
        return None

    def execute(self):
        """
        Execute the ETL workflow.

        This is the Template Method that orchestrates the ETL process:
        1. Fetch data
        2. Apply transformations (if any)
        3. Validate data quality
        4. Write to target
        """
        # Step 1: Fetch data
        df = self.fetch_data()

        # Step 2: Apply transformations (if any)
        transformation_flow = self.get_transformation_flow()
        if transformation_flow is not None:
            transformation_flow.apply(df)

        # Step 3: Validate data quality
        target_table = self.get_target_table()
        dq_report = target_table.evaluate_dataframe_compatibility(df)

        # For critical failures, abort the workflow
        # (non-critical failures like REMOVE_ROW, FLAG, LOG are already handled)
        dq_report.assert_no_critical_dq_are_failed()

        # Step 4: Write to target
        assert (
            target_table.primary_key is not None
        ), f"{target_table.table_name} domain definition does not contain a primary key which is required for upsert"

        self._data_target.upsert(df, target_table.primary_key[0])
