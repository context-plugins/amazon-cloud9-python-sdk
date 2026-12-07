from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The Amazon Resource Name (ARN) of the Cloud9 development environment to remove tags from."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """The tag names of the tags to remove from the given Cloud9 development environment."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
