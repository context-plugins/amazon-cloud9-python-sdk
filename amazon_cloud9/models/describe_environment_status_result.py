from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_aws_cloud9_operations_api import StatusAwsCloud9OperationsApiOrStr


class DescribeEnvironmentStatusResult(SdkBaseModel):
    status: StatusAwsCloud9OperationsApiOrStr
    """The status of the environment. Available values include: connecting: The environment is connecting. creating: The
    environment is being created. deleting: The environment is being deleted. error: The environment is in an error
    state. ready: The environment is ready. stopped: The environment is stopped. stopping: The environment is
    stopping."""

    message: str
    """Any informational message about the status of the environment."""


class DescribeEnvironmentStatusResultDict(TypedDict):
    status: StatusAwsCloud9OperationsApiOrStr
    message: str
