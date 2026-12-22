---
name: cvassembler
description: Generates and exports professional CVs using CVAssembler. Use when creating, assembling, updating or exporting CV documents in Markdown or PDF.
compatibility: Requires Python 3.12+. Pandoc and XeLaTeX are required for PDF export.
license: MIT
metadata:
  author: pvpeuve
  version: "1.0.0"
---

# CVAssembler

Instructions for using the CVAssembler CLI.

## When to use this skill

Use this skill when the user wants to:
- Generate a CV from modular Markdown sections.
- Export an existing CV to PDF.
- Generate both Markdown and PDF versions.

## Requirements

- Python 3.12 or later.
- CVAssembler installed and its CLI commands available.
- Pandoc and XeLaTeX for PDF export.

## Workflow

1. Check that CVAssembler is available.
2. Identify the requested operation.
3. Execute the appropriate CLI command.
4. Verify that the expected output file exists.
5. Report the result to the user.

## CLI Commands

CVAssembler provides two independent CLI commands.

### Generate Markdown

Use `cv2me` to combine the Markdown sections and generate a CV.
```bash
cv2me
```

To customize the paths:
```bash
cv2me --sections sections/ --md-output output/CV.md
```

### Export PDF

Use `pdf2me` to export an existing Markdown document to PDF.
```bash
pdf2me
```

To specify the input file and output directory:
```bash
pdf2me --input output/CV.md --output output/
```

### Generate Markdown and PDF

Use `cv2me --pdf` to generate the Markdown document and export it to PDF in the same operation.
```bash
cv2me --pdf
```

### CLI Reference

If command options or behavior are unclear, inspect the available options:
```bash
cv2me --help
pdf2me --help
```
**Do not assume unsupported commands or parameters exist.**

## Editing CV Sections

CVAssembler includes default Markdown sections bundled inside the installed package under `core/resources/sections/`.
When using a custom directory, the user can provide their own Markdown sections through the `--sections` option.
When the user requests changes to their CV:

1. Identify which section contains the requested information.
2. Locate the corresponding Markdown file in the user's working directory or custom sections directory.
3. Read the corresponding file before modifying it.
4. Preserve the existing structure and Markdown formatting.
5. Modify only the information requested by the user.
6. Do not invent personal information, qualifications or work experience.
7. If information is missing or ambiguous, ask the user before making assumptions.
8. After editing, review the changes and regenerate the CV using `cv2me`.

Do not attempt to modify the package's bundled default resources directly when CVAssembler is installed from PyPI.

Do not create a new section or modify unrelated files unless requested.

## Output Verification

After executing a command:

1. Check the command execution result.
2. Verify that the expected output file exists.
3. Check that the generated file is not empty.
4. If PDF export fails, inspect the error and verify that Pandoc and XeLaTeX are available.
5. Never report successful generation without verifying the result.

If an operation fails, explain the error and suggest an appropriate solution.