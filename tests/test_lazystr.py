from lazystr import LazyStr


def test_value():
    lz = LazyStr(lambda s: f"lazy-{s}", "string")
    assert lz.value == "lazy-string"
