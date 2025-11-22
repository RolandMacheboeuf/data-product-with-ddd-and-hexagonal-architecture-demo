from dataclasses import dataclass
from typing import Optional

from ..entities import DataQualityRule, Dataframe
from ..value_objects import Schema
from .data_quality_report import DataQualityReport


@dataclass
class Table:
    """
    Aggregate root representing a table with its data quality rules and schema.

    This is the entry point for evaluating data quality on a table.
    It coordinates the execution of all DQ rules and produces a report.

    Schema is mandatory to ensure data consistency and explicit type definitions.

    Attributes:
        table_name (str): Name of the table that will be used as unique identifier
        data_quality_rules_to_check (list[DataQualityRule]): list of data quality rule to
        evaluate before any dataframe writes to the table
        schema (Schema): Schema definition of the table and that must be respected by any
        dataframes that will write to the table
        primary_key (tuple[str, ...]): Optional composite primary key definition

    Raises:
        ValueError: If the composite primary definition use field names that are not defined in
        the schema
    """

    table_name: str
    data_quality_rules_to_check: list[DataQualityRule]
    schema: Schema
    primary_key: Optional[tuple[str, ...]] = None

    def __post_init__(self):
        """
        Validate table definition.
        """
        if self.primary_key:
            field_names = [f.name for f in self.schema.fields]
            for pk_field in self.primary_key:
                if pk_field not in field_names:
                    raise ValueError(
                        f"Primary key field '{pk_field}' not found in schema"
                    )

    def evaluate_dataframe_compatibility(
        self, dataframe: Dataframe, auto_enforce_schema: bool = False
    ) -> DataQualityReport:
        """
        Evaluate if the dataframe meets all data quality rules for this table.

        This is the main operation of the aggregate - it coordinates the
        evaluation of all DQ rules and aggregates the results.

        If enforce_schema_on_evaluation is True, the dataframe will be enforced
        to match the expected schema before running DQ rules.

        Args:
            dataframe (Dataframe): The dataframe to evaluate
            auto_enforce_schema (bool): Should the evaluation do the schema enforcing

        Returns:
            DataQualityReport: Aggregate containing all evaluation results
        """
        if auto_enforce_schema:
            dataframe.enforce_schema(self.schema)

        # Evaluate all data quality rules
        dq_report = DataQualityReport(table_name=self.table_name)
        for dqr in self.data_quality_rules_to_check:
            dq_report.add_a_data_quality_result(dqr.evaluate_dataframe(dataframe))
        return dq_report
