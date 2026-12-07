from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateEnvironment(str, Enum):
    AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_UPDATE_ENVIRONMENT = "AWSCloud9WorkspaceManagementService.UpdateEnvironment"

    __str__ = str.__str__


XAmzTargetUpdateEnvironmentOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateEnvironment | str, open_enum_validator(XAmzTargetUpdateEnvironment)
]
