from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListEnvironments(str, Enum):
    AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_LIST_ENVIRONMENTS = "AWSCloud9WorkspaceManagementService.ListEnvironments"

    __str__ = str.__str__


XAmzTargetListEnvironmentsOrStr: TypeAlias = Annotated[
    XAmzTargetListEnvironments | str, open_enum_validator(XAmzTargetListEnvironments)
]
