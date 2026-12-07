from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListEnvironmentsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """During a previous call, if there are more than 25 items in the list, only the first 25 items are returned, along
    with a unique string called a next token. To get the next batch of items in the list, call this operation again,
    adding the next token to the call. To get all of the items in the list, keep calling this operation with each
    subsequent next token that is returned, until no more next tokens are returned."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of environments to get identifiers for."""


class ListEnvironmentsRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
