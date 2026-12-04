import pickle
from typing import Any

from lazystr import LazyStr, is_lazy_str


def _make_str[**P](*args: P.args, **kwargs: P.kwargs):
    return f"lazy-{args!r}-{kwargs!r}"


def test_value():
    lz = LazyStr(lambda *args, **kwargs: f"lazy-{args!r}-{kwargs!r}", 42, "foo", x=1, y=2)
    assert lz.value == "lazy-(42, 'foo')-{'x': 1, 'y': 2}"


def test_str():
    lz = LazyStr(lambda: "lazy")
    assert str(lz) == "lazy"


def test_repr():
    lz = LazyStr(lambda: "lazy")
    assert repr(lz) == "l'lazy'"


def test_reduce():
    lz = LazyStr(_make_str, 42, "foo", x=1, y=2)
    new_lz = pickle.loads(pickle.dumps(lz))  # noqa: S301
    assert new_lz.value == "lazy-(42, 'foo')-{'x': 1, 'y': 2}"


def test_getattr():
    lz = LazyStr(lambda: "Hello, {}!")
    assert lz.format("world") == "Hello, world!"


def test_format():
    lz = LazyStr(lambda: "world")
    assert f"Hello, {lz}!" == "Hello, world!"


def test_len():
    lz = LazyStr(lambda: "lazy")
    assert len(lz) == 4


def test_iter():
    lz = LazyStr(lambda: "lazy")
    assert list(lz) == ["l", "a", "z", "y"]


def test_contains():
    lz = LazyStr(lambda: "lazy")
    assert "zy" in lz


def test_getitem():
    lz = LazyStr(lambda: "lazy")
    assert lz[-1] == "y"


def test_add():
    lz = LazyStr(lambda: "lazy")
    assert lz + " string" == "lazy string"


def test_radd():
    lz = LazyStr(lambda: "lazy")
    assert "this is " + lz == "this is lazy"


def test_mul():
    lz = LazyStr(lambda: "lazy")
    assert lz * 2 == "lazylazy"


def test_rmul():
    lz = LazyStr(lambda: "lazy")
    assert 2 * lz == "lazylazy"


def test_mod():
    lz = LazyStr(lambda: "lazy %s")
    assert lz % "string" == "lazy string"


def test_rmod():
    class RejectsLazy:
        value = "this is %s"

        def __mod__(self, other: Any) -> str:
            if is_lazy_str(other):
                return NotImplemented
            return self.value % other

    lz = LazyStr(lambda: "lazy")
    assert RejectsLazy() % lz == "this is lazy"


def test_eq():
    lz1 = LazyStr(lambda: "lazy")
    lz2 = LazyStr(lambda: "lazy")
    assert lz1 == lz2


def test_lt():
    lz1 = LazyStr(lambda: "a")
    lz2 = LazyStr(lambda: "b")
    assert lz1 < lz2


def test_le():
    lz1 = LazyStr(lambda: "a")
    lz2 = LazyStr(lambda: "a")
    assert lz1 <= lz2


def test_gt():
    lz1 = LazyStr(lambda: "b")
    lz2 = LazyStr(lambda: "a")
    assert lz1 > lz2


def test_ge():
    lz1 = LazyStr(lambda: "a")
    lz2 = LazyStr(lambda: "a")
    assert lz1 >= lz2


def test_is_lazy_str():
    assert not is_lazy_str("foo")
    assert not is_lazy_str(None)
    assert is_lazy_str(LazyStr(lambda: "lazy"))
