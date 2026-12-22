#!/usr/bin/env python3
"""
generate_cv.py

High-level wrapper that:
1. Merges sections into a single markdown file.
2. Optionally exports the markdown file into PDF.
"""

from pathlib import Path

import typer

from core.builder import build
from core.exporter import export

app = typer.Typer()


@app.command(help="Generate complete CV with both Markdown and (optional) PDF export.")
def main(
    sections: str | None = typer.Option(None, help="Directory of CV sections."),
    md_output: str = typer.Option("output/CV.md", help="Merged markdown output file."),
    pdf_output_dir: str = typer.Option("output/", help="Directory for generated PDF."),
    pdf: bool = typer.Option(False, help="Enable PDF export."),
    demo: bool = typer.Option(False, help="Generate a demo CV using placeholders."),
):
    sections_dir = Path(sections) if sections else None
    md_output_path = Path(md_output).resolve()
    pdf_output_dir = Path(pdf_output_dir).resolve()

    typer.echo("[INFO] Step 1: Merging Markdown sections...")

    builder = build(sections_dir=sections_dir, output_file=md_output_path)
    builder.save()
    if md_output_path.is_file():
        typer.echo(f"[OK] Markdown generated at {md_output_path}")
    else:
        typer.echo("[ERROR] Markdown file was not generated.")
        raise typer.Exit(code=1)

    if pdf:
        typer.echo("[INFO] Step 2: Exporting to PDF...")
        exporter = export(input_file=md_output_path, output_dir=pdf_output_dir)
        pdf_file = exporter.to_pdf()
        if pdf_file.is_file():
            typer.echo(f"[OK] PDF generated at {pdf_file}")
        else:
            typer.echo("[ERROR] PDF file was not generated.")
            raise typer.Exit(code=1)

    if demo:
        typer.echo("[INFO] Demo mode enabled. Generated demo CV for CI/CD.")


if __name__ == "__main__":
    app()
