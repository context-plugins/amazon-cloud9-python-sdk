from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateEnvironmentEc22ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateEnvironmentEc22Error:
    def map(self, status_code: int, content: bytes) -> CreateEnvironmentEc22ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_environment_ec22_error_mapper: Final[ErrorMapper[CreateEnvironmentEc22ErrorBody]] = _CreateEnvironmentEc22Error()
