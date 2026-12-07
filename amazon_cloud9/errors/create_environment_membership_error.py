from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateEnvironmentMembershipErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateEnvironmentMembershipError:
    def map(self, status_code: int, content: bytes) -> CreateEnvironmentMembershipErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_environment_membership_error_mapper: Final[
    ErrorMapper[CreateEnvironmentMembershipErrorBody]
] = _CreateEnvironmentMembershipError()
