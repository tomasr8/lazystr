from __future__ import annotations

from functools import partial
from typing import TYPE_CHECKING, Any, SupportsIndex


if TYPE_CHECKING:
    from collections.abc import Callable, Iterator

    from typing_extensions import TypeIs

__version__ = "1.1.0"


type StrLike = str | LazyStr


class LazyStr[**P]:
    __slots__ = ("_args", "_f", "_kwargs")

    def __init__(self, f: Callable[P, str], /, *args: P.args, **kwargs: P.kwargs) -> None:
        self._f = f
        self._args = args
        self._kwargs = kwargs

    @property
    def value(self) -> str:
        return self._f(*self._args, **self._kwargs)

    def __getattr__(self, name: str) -> Any:
        return getattr(self.value, name)

    def __str__(self) -> str:
        return self.value

    def __repr__(self) -> str:
        return f"l{self.value!r}"

    def __reduce__(self) -> tuple:
        return partial(type(self), self._f, *self._args, **self._kwargs), ()

    def __format__(self, format_spec: str) -> str:
        return format(self.value, format_spec)

    def __len__(self) -> int:
        return len(self.value)

    def __iter__(self) -> Iterator[str]:
        return iter(self.value)

    def __contains__(self, key: str) -> bool:
        return key in self.value

    def __getitem__(self, key: SupportsIndex | slice) -> str:
        return self.value[key]

    def __add__(self, other: StrLike) -> str:
        return self.value + other

    def __radd__(self, other: str) -> str:
        return other + self.value

    def __mul__(self, other: SupportsIndex) -> str:
        return self.value * other

    __rmul__ = __mul__

    def __mod__(self, other: object) -> str:
        return self.value % other

    def __rmod__(self, other: Any) -> Any:
        return other % self.value

    def __eq__(self, other: object) -> bool:
        return self.value == other

    def __lt__(self, other: StrLike) -> bool:
        return self.value < other

    def __le__(self, other: StrLike) -> bool:
        return self.value <= other

    def __gt__(self, other: StrLike) -> bool:
        return self.value > other

    def __ge__(self, other: StrLike) -> bool:
        return self.value >= other


def is_lazy_str(obj: Any) -> TypeIs[LazyStr]:
    return isinstance(obj, LazyStr)
