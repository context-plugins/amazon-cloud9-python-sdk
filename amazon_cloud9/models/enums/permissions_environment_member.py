from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PermissionsEnvironmentMember(str, Enum):
    """The type of environment member permissions associated with this environment member. Available values include:
    owner: Owns the environment. read-only: Has read-only access to the environment. read-write: Has read-write access
    to the environment."""

    OWNER = "owner"
    READ_WRITE = "read-write"
    READ_ONLY = "read-only"

    __str__ = str.__str__


PermissionsEnvironmentMemberOrStr: TypeAlias = Annotated[
    PermissionsEnvironmentMember | str, open_enum_validator(PermissionsEnvironmentMember)
]
