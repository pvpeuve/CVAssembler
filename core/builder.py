"""
builder.py
-----------

Responsible for merging CV sections into a single Markdown file.
This module provides the CVBuilder class with basic structure.

"""

from importlib.resources import files
from pathlib import Path

from core.parser import PathParser


class build:
    """
    Builds a unified CV from modular markdown sections.
    """

    def __init__(
        self,
        sections_dir: str | Path | None = None,
        output_file: str | Path = "output/CV.md",
    ):
        self.pathparser = PathParser(__file__)
        if sections_dir is None:
            self.sections_dir = files("core.resources").joinpath("sections")
        else:
            self.sections_dir = self.pathparser.resolve_path_2p(sections_dir).resolve()
        self.output_file = Path(output_file).resolve()

    def merge(self) -> str:
        parts = []
        SECTION_ORDER = [
            "perfil",
            "contacto",
            "educacion",
            "experiencia",
            "habilidades_tecnicas",
            "habilidades_blandas",
            "idiomas",
            "certificaciones",
            "proyectos",
        ]
        for name in SECTION_ORDER:
            path = self.sections_dir / f"{name}.md"

            if path.is_file():
                parts.append(path.read_text(encoding="utf-8"))
            else:
                parts.append(f"<!-- Missing section: {name} -->")

        return "\n\n".join(parts)

    def save(self) -> None:
        """Writes merged content to output_file."""
        content = self.merge()
        self.output_file.parent.mkdir(parents=True, exist_ok=True)
        self.output_file.write_text(content, encoding="utf-8")
