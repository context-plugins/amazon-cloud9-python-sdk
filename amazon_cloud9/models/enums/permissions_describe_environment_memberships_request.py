from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PermissionsDescribeEnvironmentMembershipsRequest(str, Enum):
    OWNER = "owner"
    READ_WRITE = "read-write"
    READ_ONLY = "read-only"

    __str__ = str.__str__


PermissionsDescribeEnvironmentMembershipsRequestOrStr: TypeAlias = Annotated[
    PermissionsDescribeEnvironmentMembershipsRequest | str,
    open_enum_validator(PermissionsDescribeEnvironmentMembershipsRequest),
]
