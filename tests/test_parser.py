from core.parser import SectionParser


def test_parser_loads_sections():
    """Parser must return the loaded and combined sections as a string."""

    parser = SectionParser("sections")
    result = parser.load_section("perfil")
    assert isinstance(result, str)
