from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PermissionsUpdateEnvironmentMembershipRequest(str, Enum):
    """The replacement type of environment member permissions you want to associate with this environment member.
    Available values include: read-only: Has read-only access to the environment. read-write: Has read-write access to
    the environment."""

    READ_WRITE = "read-write"
    READ_ONLY = "read-only"

    __str__ = str.__str__


PermissionsUpdateEnvironmentMembershipRequestOrStr: TypeAlias = Annotated[
    PermissionsUpdateEnvironmentMembershipRequest | str,
    open_enum_validator(PermissionsUpdateEnvironmentMembershipRequest),
]
