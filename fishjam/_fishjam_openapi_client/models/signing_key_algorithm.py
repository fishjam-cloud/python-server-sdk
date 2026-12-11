from enum import Enum


class SigningKeyAlgorithm(str, Enum):
    """Signing algorithm"""

    RS256 = "RS256"

    def __str__(self) -> str:
        return str(self.value)
