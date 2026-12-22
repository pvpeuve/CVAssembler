#!/usr/bin/env python3
"""
export_pdf.py

CLI tool that converts a unified markdown CV into PDF.
"""

from pathlib import Path

import typer

from core.exporter import export

app = typer.Typer()


@app.command(help="Export Markdown CV to PDF.")
def main(
    input: str = typer.Option("output/CV.md", help="Input markdown file."),
    output: str = typer.Option("output/", help="Output directory for PDF."),
):
    input_file = Path(input).resolve()
    output_dir = Path(output).resolve()
    exporter = export(input_file=input_file, output_dir=output_dir)
    typer.echo(f"[INFO] Exporting {input_file} to PDF...")
    pdf_file = exporter.to_pdf()
    if pdf_file.is_file:
        typer.echo(f"[OK] PDF generated at: {pdf_file}")
    else:
        typer.echo("[ERROR] PDF file was not generated.")
        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()
