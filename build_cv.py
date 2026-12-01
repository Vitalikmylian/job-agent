#!/usr/bin/env python3
"""Compile a tailored Markdown CV into a styled A4 PDF using WeasyPrint.

Usage:
    ./build_cv.py <input_md_path> <company_slug> [candidate_name]

Environment Variables:
    CANDIDATE_NAME  Optional default candidate name used in the output filename
                    (overridden by the 3rd CLI argument; defaults to "Candidate").
"""

import os
import sys
from pathlib import Path

import markdown
from weasyprint import HTML


def sanitize_slug(value: str) -> str:
    """Convert an arbitrary string into a filesystem-safe identifier."""
    return "".join(c if c.isalnum() or c in ("-", "_") else "_" for c in value).strip("_")


def main() -> None:
    if len(sys.argv) < 3:
        print("Usage: ./build_cv.py <input_md_path> <company_slug> [candidate_name]")
        sys.exit(1)

    md_path = Path(sys.argv[1]).expanduser().resolve()
    slug = sanitize_slug(sys.argv[2])
    raw_name = sys.argv[3] if len(sys.argv) >= 4 else os.environ.get("CANDIDATE_NAME", "Candidate")
    author_slug = sanitize_slug(raw_name) or "Candidate"

    if not md_path.exists():
        print(f"Error: File not found: {md_path}")
        sys.exit(1)

    if not slug:
        print("Error: company_slug must contain at least one alphanumeric character.")
        sys.exit(1)

    base_dir = Path(__file__).resolve().parent
    css_path = base_dir / "templates" / "cv_style.css"
    if not css_path.exists():
        print(f"Error: Stylesheet not found: {css_path}")
        sys.exit(1)

    out_dir = base_dir / "ready" / slug
    out_dir.mkdir(parents=True, exist_ok=True)

    md_text = md_path.read_text(encoding="utf-8")
    html_body = markdown.markdown(md_text, extensions=["extra", "sane_lists"])

    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="stylesheet" href="{css_path.as_uri()}">
</head>
<body>
{html_body}
</body>
</html>"""

    pdf_path = out_dir / f"{author_slug}_CV_{slug}.pdf"
    HTML(string=full_html, base_url=str(base_dir)).write_pdf(str(pdf_path))
    print(f"SUCCESS: {pdf_path}")


if __name__ == "__main__":
    main()
