from core.builder import build


def test_builder_merge():
    """Builder must return the merged CV content as a string"""

    builder = build()
    merged = builder.merge()
    assert isinstance(merged, str)
