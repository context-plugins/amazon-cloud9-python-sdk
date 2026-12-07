from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListEnvironmentsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more than 25 items in the list, only the first 25 items are returned, along with a unique string
    called a next token. To get the next batch of items in the list, call this operation again, adding the next token to
    the call."""

    environment_ids: Optional[list[str]] = Field(default=UNSET, alias="environmentIds")
    """The list of environment identifiers."""


class ListEnvironmentsResultDict(TypedDict):
    next_token: NotRequired[str]
    environment_ids: NotRequired[list[str]]
