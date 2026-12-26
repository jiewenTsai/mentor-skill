#!/usr/bin/env python3
"""Convert a paper-brew rehydrated Markdown manuscript into a styled APA Word (.docx).

Features:
- Strips internal `> **編排架構**` / `> **編排說明**` callout lines automatically.
- Converts `\\tag{n}` inside display equations into `\\qquad (n)` so Pandoc renders
  clean native Word OMML equations.
- Formats typography for Traditional Chinese + English academic manuscripts
  (`微軟正黑體` + `Times New Roman`, 11.5pt body, 1.45 line spacing, 1-inch margins).
- Styles every Markdown pipe table into an academic APA three-line table
  (1.5pt top/bottom borders, 0.75pt header bottom border, #F5F5F5 header shading,
  no vertical borders, `cantSplit`, `tblHeader`).

Usage:
    uv run --with python-docx python md_to_apa_docx.py input.md [output.docx]
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from docx import Document
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor


def find_pandoc() -> str:
    found = shutil.which("pandoc")
    if found:
        return found
    candidates = [
        Path(os.environ.get("LOCALAPPDATA", "")) / "Programs/Quarto/bin/tools/pandoc.exe",
        Path("C:/Program Files/Quarto/bin/tools/pandoc.exe"),
        Path("C:/Program Files/RStudio/resources/app/bin/quarto/bin/tools/pandoc.exe"),
        Path("/usr/local/bin/pandoc"),
        Path("/opt/homebrew/bin/pandoc"),
    ]
    for c in candidates:
        if c.is_file():
            return str(c)
    raise FileNotFoundError("Could not locate pandoc executable. Install Pandoc or Quarto.")


def preprocess_markdown(md_text: str) -> str:
    # Remove internal paper-brew scaffolding callouts
    md_text = re.sub(r"(?m)^>\s*\*\*編排(?:架構|說明)\*\*.*\r?\n?", "", md_text)
    # Replace \tag{...} with \qquad (...) for clean Pandoc OMML rendering
    md_text = re.sub(r"\\tag\{([^}]+)\}", r"\\qquad (\1)", md_text)
    return md_text


def set_font(
    style_or_run,
    ea_font: str = "微軟正黑體",
    latin_font: str = "Times New Roman",
    size_pt: float | None = None,
    bold: bool | None = None,
    color: RGBColor | None = None,
) -> None:
    font = style_or_run.font
    font.name = latin_font
    rPr = style_or_run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), latin_font)
    rFonts.set(qn("w:hAnsi"), latin_font)
    rFonts.set(qn("w:eastAsia"), ea_font)
    rFonts.set(qn("w:cs"), latin_font)
    if size_pt is not None:
        font.size = Pt(size_pt)
    if bold is not None:
        font.bold = bold
    if color is not None:
        font.color.rgb = color


def style_docx(docx_path: Path, ea_font: str = "微軟正黑體", latin_font: str = "Times New Roman") -> int:
    doc = Document(str(docx_path))

    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    normal = doc.styles["Normal"]
    set_font(normal, ea_font=ea_font, latin_font=latin_font, size_pt=11.5, color=RGBColor(0x1A, 0x1A, 0x1A))
    normal.paragraph_format.line_spacing = 1.45
    normal.paragraph_format.space_after = Pt(6)

    for h_name, sz in [("Heading 1", 16), ("Heading 2", 13.5), ("Heading 3", 12)]:
        if h_name in doc.styles:
            st = doc.styles[h_name]
            set_font(st, ea_font=ea_font, latin_font=latin_font, size_pt=sz, bold=True, color=RGBColor(0x11, 0x11, 0x11))
            st.paragraph_format.space_before = Pt(14 if h_name != "Heading 3" else 10)
            st.paragraph_format.space_after = Pt(6)

    for p in doc.paragraphs:
        for r in p.runs:
            set_font(r, ea_font=ea_font, latin_font=latin_font)

    for table in doc.tables:
        table.autofit = False
        tblPr = table._tbl.tblPr
        for child in list(tblPr):
            if child.tag == qn("w:tblBorders"):
                tblPr.remove(child)
        borders = parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            '  <w:top w:val="single" w:sz="12" w:space="0" w:color="000000"/>'
            '  <w:bottom w:val="single" w:sz="12" w:space="0" w:color="000000"/>'
            '  <w:left w:val="none"/>'
            '  <w:right w:val="none"/>'
            '  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="D9D9D9"/>'
            '  <w:insideV w:val="none"/>'
            "</w:tblBorders>"
        )
        tblPr.append(borders)

        tblCellMar = parse_xml(
            f'<w:tblCellMar {nsdecls("w")}>'
            '  <w:top w:w="90" w:type="dxa"/>'
            '  <w:bottom w:w="90" w:type="dxa"/>'
            '  <w:left w:w="120" w:type="dxa"/>'
            '  <w:right w:w="120" w:type="dxa"/>'
            "</w:tblCellMar>"
        )
        tblPr.append(tblCellMar)

        n_cols = len(table.columns)
        if n_cols == 4:
            col_widths = [Inches(1.30), Inches(1.90), Inches(1.90), Inches(1.40)]
        else:
            even = Inches(6.5 / max(n_cols, 1))
            col_widths = [even] * n_cols

        for r_idx, row in enumerate(table.rows):
            trPr = row._tr.get_or_add_trPr()
            trPr.append(OxmlElement("w:cantSplit"))
            if r_idx == 0:
                trPr.append(OxmlElement("w:tblHeader"))
            for c_idx, cell in enumerate(row.cells):
                if c_idx < len(col_widths):
                    cell.width = col_widths[c_idx]
                tcPr = cell._tc.get_or_add_tcPr()
                if r_idx == 0:
                    tcBorders = parse_xml(
                        f'<w:tcBorders {nsdecls("w")}>'
                        '  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
                        "</w:tcBorders>"
                    )
                    tcPr.append(tcBorders)
                    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F5F5F5"/>')
                    tcPr.append(shd)
                for p in cell.paragraphs:
                    p.paragraph_format.space_before = Pt(2)
                    p.paragraph_format.space_after = Pt(2)
                    p.paragraph_format.line_spacing = 1.25
                    for r in p.runs:
                        set_font(
                            r,
                            ea_font=ea_font,
                            latin_font=latin_font,
                            size_pt=10,
                            bold=(r_idx == 0 or c_idx == 0),
                        )

    doc.save(str(docx_path))
    return len(doc.tables)


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python md_to_apa_docx.py input.md [output.docx]", file=sys.stderr)
        sys.exit(1)

    in_path = Path(sys.argv[1]).resolve()
    out_path = Path(sys.argv[2]).resolve() if len(sys.argv) >= 3 else in_path.with_suffix(".docx")

    raw_md = in_path.read_text(encoding="utf-8")
    cleaned_md = preprocess_markdown(raw_md)

    pandoc = find_pandoc()
    with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8", delete=False) as tmp:
        tmp.write(cleaned_md)
        tmp_path = Path(tmp.name)

    try:
        subprocess.run(
            [pandoc, str(tmp_path), "-o", str(out_path), "--from=markdown+pipe_tables+tex_math_dollars"],
            check=True,
        )
    finally:
        tmp_path.unlink(missing_ok=True)

    n_tables = style_docx(out_path)
    print(f"Converted {in_path.name} -> {out_path} ({n_tables} APA table(s) styled).")


if __name__ == "__main__":
    main()
