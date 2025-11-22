from dataclasses import dataclass
from typing import Protocol
from abc import abstractmethod

from .dataframe import Dataframe


@dataclass
class TransformationRule(Protocol):
    """
    Entity protocol representing a transformation rule with unique identity.

    Each transformation rule has a unique ID and defines how to transform
    a dataframe in place.

    Attributes:
        tfr_id (str): unique identifier for this transformation rule
    """

    tfr_id: str

    @abstractmethod
    def apply(self, dataframe: Dataframe):
        """
        Apply the transformation rule to the dataframe (in-place modification).

        Args:
            dataframe (Dataframe): The dataframe to transform
        """
