from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTagResource(str, Enum):
    AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_TAG_RESOURCE = "AWSCloud9WorkspaceManagementService.TagResource"

    __str__ = str.__str__


XAmzTargetTagResourceOrStr: TypeAlias = Annotated[
    XAmzTargetTagResource | str, open_enum_validator(XAmzTargetTagResource)
]
