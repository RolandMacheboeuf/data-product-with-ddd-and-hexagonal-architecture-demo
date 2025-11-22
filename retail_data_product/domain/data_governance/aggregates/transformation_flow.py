from dataclasses import dataclass

from ..entities import TransformationRule, Dataframe


@dataclass
class TransformationFlow:
    """
    Aggregate root representing a sequence of transformation rules.

    This aggregate ensures that transformations are applied in the correct
    order and as a single unit of work.

    Attributes:
        transformation_flow_name (str): Name of the transformation flow that will be used
        as identifier
        ordered_transformation_rule (list[TransformationRule]): Ordered list of transforamation
        rule to be applied
        origin (str): Declarative name of where the transformation flow should start
        (ie a Table or DataSource)
        target (str): Declarative target name of the transformation flow (most likely a Table)
    """

    transformation_flow_name: str
    ordered_transformation_rule: list[TransformationRule]
    origin: str
    target: str

    def apply(self, dataframe: Dataframe):
        """
        Apply all transformation rules in sequence to the dataframe.

        This is the main operation of the aggregate - it coordinates the
        execution of all transformation rules in order.

        Args:
            dataframe: The dataframe to transform (modified in place)
        """
        for tr in self.ordered_transformation_rule:
            tr.apply(dataframe)
