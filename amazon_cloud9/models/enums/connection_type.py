from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionType(str, Enum):
    """The connection type used for connecting to an Amazon EC2 environment. Valid values are CONNECT_SSH (default) and
    CONNECT_SSM (connected through Amazon EC2 Systems Manager). For more information, see Accessing no-ingress EC2
    instances with Amazon EC2 Systems Manager in the Cloud9 User Guide."""

    CONNECT_SSH = "CONNECT_SSH"
    CONNECT_SSM = "CONNECT_SSM"

    __str__ = str.__str__


ConnectionTypeOrStr: TypeAlias = Annotated[ConnectionType | str, open_enum_validator(ConnectionType)]
