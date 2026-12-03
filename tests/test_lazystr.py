from lazystr import LazyStr, is_lazy_str


def test_value():
    lz = LazyStr(lambda *args, **kwargs: f"lazy-{args!r}-{kwargs!r}", 42, "foo", x=1, y=2)
    assert lz.value == "lazy-(42, 'foo')-{'x': 1, 'y': 2}"


def test_str():
    lz = LazyStr(lambda: "lazy")
    assert str(lz) == "lazy"


def test_repr():
    lz = LazyStr(lambda: "lazy")
    assert repr(lz) == "l'lazy'"


def test_getattr():
    lz = LazyStr(lambda: "Hello, {}!")
    assert lz.format("world") == "Hello, world!"


def test_format():
    lz = LazyStr(lambda: "world")
    assert f"Hello, {lz}!" == "Hello, world!"


def test_len():
    lz = LazyStr(lambda: "lazy")
    assert len(lz) == 4


def test_is_lazy_str():
    assert not is_lazy_str("foo")
    assert not is_lazy_str(None)
    assert is_lazy_str(LazyStr(lambda: "lazy"))
