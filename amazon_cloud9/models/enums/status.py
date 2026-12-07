from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """The current creation or deletion lifecycle state of the environment. CREATING: The environment is in the process
    of being created. CREATED: The environment was successfully created. CREATE_FAILED: The environment failed to be
    created. DELETING: The environment is in the process of being deleted. DELETE_FAILED: The environment failed to
    delete."""

    CREATING = "CREATING"
    CREATED = "CREATED"
    CREATE_FAILED = "CREATE_FAILED"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
