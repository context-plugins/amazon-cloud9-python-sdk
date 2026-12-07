from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.managed_credentials_action import ManagedCredentialsActionOrStr


class UpdateEnvironmentRequest(SdkBaseModel):
    environment_id: str = Field(alias="environmentId")
    """The ID of the environment to change settings."""

    name: Optional[str] = UNSET
    """A replacement name for the environment."""

    description: Optional[str] = UNSET
    """Any new or replacement description for the environment."""

    managed_credentials_action: Optional[ManagedCredentialsActionOrStr] = Field(
        default=UNSET, alias="managedCredentialsAction"
    )
    """Allows the environment owner to turn on or turn off the Amazon Web Services managed temporary credentials for an
    Cloud9 environment by using one of the following values: ENABLE DISABLE Only the environment owner can change the
    status of managed temporary credentials. An AccessDeniedException is thrown if an attempt to turn on or turn off
    managed temporary credentials is made by an account that's not the environment owner."""


class UpdateEnvironmentRequestDict(TypedDict):
    environment_id: str
    name: NotRequired[str]
    description: NotRequired[str]
    managed_credentials_action: NotRequired[ManagedCredentialsActionOrStr]
