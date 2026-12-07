from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCloud9OperationsApi(str, Enum):
    """The status of the environment. Available values include: connecting: The environment is connecting. creating: The
    environment is being created. deleting: The environment is being deleted. error: The environment is in an error
    state. ready: The environment is ready. stopped: The environment is stopped. stopping: The environment is
    stopping."""

    ERROR = "error"
    CREATING = "creating"
    CONNECTING = "connecting"
    READY = "ready"
    STOPPING = "stopping"
    STOPPED = "stopped"
    DELETING = "deleting"

    __str__ = str.__str__


StatusAwsCloud9OperationsApiOrStr: TypeAlias = Annotated[
    StatusAwsCloud9OperationsApi | str, open_enum_validator(StatusAwsCloud9OperationsApi)
]
