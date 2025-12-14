from dataclasses import dataclass
from typing import Protocol
from abc import abstractmethod

from ..entities.dataframe import Dataframe


@dataclass
class TransformationRule(Protocol):
    """
    Value Object protocol representing a transformation rule definition.

    Rules are immutable definitions of transformations. They define:
    - What transformation to apply (via apply method)
    - Configuration parameters set at creation

    Attributes:
        tfr_id (str): Unique identifier for this transformation rule
    """

    tfr_id: str

    @abstractmethod
    def apply(self, dataframe: Dataframe):
        """
        Apply the transformation rule to the dataframe (in-place modification).

        Args:
            dataframe (Dataframe): The dataframe to transform
        """
