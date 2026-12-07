from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionTypeEnvironment(str, Enum):
    """The connection type used for connecting to an Amazon EC2 environment. CONNECT_SSH is selected by default."""

    CONNECT_SSH = "CONNECT_SSH"
    CONNECT_SSM = "CONNECT_SSM"

    __str__ = str.__str__


ConnectionTypeEnvironmentOrStr: TypeAlias = Annotated[
    ConnectionTypeEnvironment | str, open_enum_validator(ConnectionTypeEnvironment)
]
