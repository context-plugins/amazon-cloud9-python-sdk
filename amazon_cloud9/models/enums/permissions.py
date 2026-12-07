from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Permissions(str, Enum):
    """The type of environment member permissions you want to associate with this environment member. Available values
    include: read-only: Has read-only access to the environment. read-write: Has read-write access to the
    environment."""

    READ_WRITE = "read-write"
    READ_ONLY = "read-only"

    __str__ = str.__str__


PermissionsOrStr: TypeAlias = Annotated[Permissions | str, open_enum_validator(Permissions)]
