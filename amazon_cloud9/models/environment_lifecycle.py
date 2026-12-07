from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr


class EnvironmentLifecycle(SdkBaseModel):
    status: Optional[StatusOrStr] = UNSET
    """The current creation or deletion lifecycle state of the environment. CREATING: The environment is in the process
    of being created. CREATED: The environment was successfully created. CREATE_FAILED: The environment failed to be
    created. DELETING: The environment is in the process of being deleted. DELETE_FAILED: The environment failed to
    delete."""

    reason: Optional[str] = UNSET
    """Any informational message about the lifecycle state of the environment."""

    failure_resource: Optional[str] = Field(default=UNSET, alias="failureResource")
    """If the environment failed to delete, the Amazon Resource Name (ARN) of the related Amazon Web Services
    resource."""


class EnvironmentLifecycleDict(TypedDict):
    status: NotRequired[StatusOrStr]
    reason: NotRequired[str]
    failure_resource: NotRequired[str]
