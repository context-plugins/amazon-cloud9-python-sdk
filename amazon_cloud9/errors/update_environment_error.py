from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateEnvironmentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateEnvironmentError:
    def map(self, status_code: int, content: bytes) -> UpdateEnvironmentErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_environment_error_mapper: Final[ErrorMapper[UpdateEnvironmentErrorBody]] = _UpdateEnvironmentError()
