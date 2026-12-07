from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagedCredentialsAction(str, Enum):
    """Allows the environment owner to turn on or turn off the Amazon Web Services managed temporary credentials for an
    Cloud9 environment by using one of the following values: ENABLE DISABLE Only the environment owner can change the
    status of managed temporary credentials. An AccessDeniedException is thrown if an attempt to turn on or turn off
    managed temporary credentials is made by an account that's not the environment owner."""

    ENABLE = "ENABLE"
    DISABLE = "DISABLE"

    __str__ = str.__str__


ManagedCredentialsActionOrStr: TypeAlias = Annotated[
    ManagedCredentialsAction | str, open_enum_validator(ManagedCredentialsAction)
]
