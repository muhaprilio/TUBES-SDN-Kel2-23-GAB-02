#!/usr/bin/env python3
"""Build IEEE-formatted Word report (.docx) from polished Markdown draft.

Copies the official template read-only (never mutates the template), preserves
its exact 3-section A4 layout (Sec 1: single-column header, Sec 2: 2-column
IEEE body, Sec 3: single-column nextPage Lampiran A-C), fixes the template's
Gungsuh font on Equation (2) to Times New Roman, and produces crisp IEEE
tables, hanging-indent 8pt references, tabbed equations (1)-(3), and
embedded 300 DPI figures (Gbr. 1-9 including 6a/6b).
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
import zipfile
from pathlib import Path
from typing import List, Optional, Tuple

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor, Twips
from PIL import Image

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_TEMPLATE = (
    REPO_ROOT
    / "references"
    / "template laporan"
    / "Template Laporan Tugas Besar SDN GANJIL 2627.docx"
)
DEFAULT_INPUT = REPO_ROOT / "report" / "draft-paper-polished.md"
DEFAULT_OUTPUT = REPO_ROOT / "report" / "Draft_Laporan_SDN_Kel2_23-GAB-02.docx"

FONT_SERIF = "Times New Roman"
FONT_MONO = "Courier New"

# Template A4 dimensions and margins (dxa / twips)
PAGE_W_DXA = 11906
PAGE_H_DXA = 16838
MAR_TOP_DXA = 1077
MAR_BOT_DXA = 2438
MAR_LEFT_DXA = 812
MAR_RIGHT_DXA = 812
COL_GAP_DXA = 239
COL_WIDTH_DXA = 5021  # template uses 5021.5; integer twip 5021 + 239 + 5021 = 10281 (~10282)
SINGLE_WIDTH_DXA = PAGE_W_DXA - MAR_LEFT_DXA - MAR_RIGHT_DXA  # 10282 dxa

# Custom image target widths (in inches) to fit nicely inside 3.487 in IEEE column
IMAGE_WIDTH_OVERRIDES = {
    "gbr1_asli": 2.15,  # portrait (1046x1404), keeps height ~2.89 in
    "gbr2_rancangan": 3.30,
    "gbr3_pingall": 3.30,
    "gbr4_wireshark": 3.30,
    "gbr5_dump_flows": 3.30,
    "gbr6a_stp_failover": 3.30,
    "gbr6b_stp_failover_ovs": 3.30,
    "gbr7_throughput": 3.25,
    "gbr8_packet_loss": 3.25,
    "gbr9_jitter": 3.25,
    "gbr10_delay": 3.25,
}
DEFAULT_IMG_WIDTH_IN = 3.28

# Explicit column widths (dxa) matching official template 1:1
TABLE_COL_WIDTHS = {
    "I": [1900, 1400, 1740],  # 5040 dxa (3 cols)
    "II": [2000, 3040],  # 5040 dxa (2 cols)
    "III": [1080, 1080, 820, 680, 1380],  # 5040 dxa (5 cols)
    "III_6": [960, 680, 740, 720, 620, 1320],  # 5040 dxa (6 cols with Delay)
    "LAMPIRAN_A": [500, 3200, 1700, 4880],  # 10280 dxa (4 cols)
}

INLINE_TOKEN_RE = re.compile(
    r"(\*\*\*[^*]+\*\*\*|\*\*[^*]+\*\*|`[^`]+`|\*[^*\n]+\*)"
)
IMG_MARKER_RE = re.compile(r"^\[\[IMG:([^|\]]+)\|([^|\]]+)\|(.+)\]\]$")
EQ_MARKER_RE = re.compile(r"^\[\[EQ:([^|\]]+)\|([^\]]+)\]\]$")
EQ_PLAIN_RE = re.compile(r"^(.+?)\s{2,}\((\d+)\)$")
TABLE_TITLE_RE = re.compile(r"^\*\*(Tabel\s+[IVX]+)\.\s+(.+?)\*\*$", re.IGNORECASE)
REF_LINE_RE = re.compile(r"^\[(\d+)\]\s*(.+)$")


def set_run_font(
    run,
    font_name: str = FONT_SERIF,
    size_pt: Optional[float] = 10.0,
    bold: Optional[bool] = None,
    italic: Optional[bool] = None,
    small_caps: Optional[bool] = None,
    color_hex: str = "000000",
) -> None:
    """Explicitly configure all Word rFonts slots + size/weight/color."""
    run.font.name = font_name
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), font_name)
    if size_pt is not None:
        run.font.size = Pt(size_pt)
        sz_val = str(int(round(size_pt * 2)))
        szCs = rPr.find(qn("w:szCs"))
        if szCs is None:
            szCs = OxmlElement("w:szCs")
            rPr.append(szCs)
        szCs.set(qn("w:val"), sz_val)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if small_caps is not None:
        run.font.small_caps = small_caps
    if color_hex:
        run.font.color.rgb = RGBColor.from_string(color_hex)


def configure_styles(doc: Document) -> None:
    """Enforce Times New Roman across Normal, Heading 1, and Heading 2."""
    normal = doc.styles["normal"]
    normal.font.name = FONT_SERIF
    normal.font.size = Pt(10)
    normal.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    rPr = normal.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), FONT_SERIF)

    # Clear extra paragraph spacing defaults
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(0)
    normal.paragraph_format.line_spacing = 1.0

    h1 = doc.styles["Heading 1"]
    h1.font.name = FONT_SERIF
    h1.font.size = Pt(10)
    h1.font.bold = False
    h1.font.italic = False
    h1.font.small_caps = True
    h1.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    h1.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h1.paragraph_format.space_before = Pt(10)
    h1.paragraph_format.space_after = Pt(4)
    h1.paragraph_format.keep_with_next = True
    h1_rPr = h1.element.get_or_add_rPr()
    h1_rf = h1_rPr.find(qn("w:rFonts"))
    if h1_rf is None:
        h1_rf = OxmlElement("w:rFonts")
        h1_rPr.insert(0, h1_rf)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        h1_rf.set(qn(attr), FONT_SERIF)

    h2 = doc.styles["Heading 2"]
    h2.font.name = FONT_SERIF
    h2.font.size = Pt(10)
    h2.font.bold = False
    h2.font.italic = True
    h2.font.small_caps = False
    h2.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    h2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(3)
    h2.paragraph_format.keep_with_next = True
    h2_rPr = h2.element.get_or_add_rPr()
    h2_rf = h2_rPr.find(qn("w:rFonts"))
    if h2_rf is None:
        h2_rf = OxmlElement("w:rFonts")
        h2_rPr.insert(0, h2_rf)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        h2_rf.set(qn(attr), FONT_SERIF)


def apply_sect_props(
    sect_pr,
    num_cols: int = 1,
    start_type: Optional[str] = None,
    page_num_start: Optional[int] = None,
) -> None:
    """Configure a <w:sectPr> element to match the official template exactly."""
    for child in list(sect_pr):
        sect_pr.remove(child)

    if start_type:
        t = OxmlElement("w:type")
        t.set(qn("w:val"), start_type)
        sect_pr.append(t)

    pgSz = OxmlElement("w:pgSz")
    pgSz.set(qn("w:w"), str(PAGE_W_DXA))
    pgSz.set(qn("w:h"), str(PAGE_H_DXA))
    pgSz.set(qn("w:orient"), "portrait")
    sect_pr.append(pgSz)

    pgMar = OxmlElement("w:pgMar")
    pgMar.set(qn("w:top"), str(MAR_TOP_DXA))
    pgMar.set(qn("w:right"), str(MAR_RIGHT_DXA))
    pgMar.set(qn("w:bottom"), str(MAR_BOT_DXA))
    pgMar.set(qn("w:left"), str(MAR_LEFT_DXA))
    pgMar.set(qn("w:header"), "0")
    pgMar.set(qn("w:footer"), "0")
    sect_pr.append(pgMar)

    if page_num_start is not None:
        pn = OxmlElement("w:pgNumType")
        pn.set(qn("w:start"), str(page_num_start))
        sect_pr.append(pn)

    if num_cols == 2:
        cols = OxmlElement("w:cols")
        cols.set(qn("w:equalWidth"), "0")
        cols.set(qn("w:num"), "2")
        c1 = OxmlElement("w:col")
        c1.set(qn("w:w"), "5021.5")
        c1.set(qn("w:space"), str(COL_GAP_DXA))
        c2 = OxmlElement("w:col")
        c2.set(qn("w:w"), "5021.5")
        c2.set(qn("w:space"), "0")
        cols.append(c1)
        cols.append(c2)
        sect_pr.append(cols)


def clear_document_body(doc: Document) -> None:
    """Remove all existing paragraphs/tables while retaining the final sectPr."""
    body = doc.element.body
    for child in list(body):
        if child.tag != qn("w:sectPr"):
            body.remove(child)


def add_section_break_after_last_paragraph(
    doc: Document,
    num_cols: int,
    start_type: Optional[str] = None,
    page_num_start: Optional[int] = None,
) -> None:
    """Attach a <w:sectPr> to the last paragraph's <w:pPr> to close a section."""
    p = doc.paragraphs[-1]
    pPr = p._p.get_or_add_pPr()
    old = pPr.find(qn("w:sectPr"))
    if old is not None:
        pPr.remove(old)
    sect_pr = OxmlElement("w:sectPr")
    apply_sect_props(
        sect_pr,
        num_cols=num_cols,
        start_type=start_type,
        page_num_start=page_num_start,
    )
    pPr.append(sect_pr)


def add_inline_runs(
    p,
    text: str,
    base_size: float = 10.0,
    base_bold: bool = False,
    base_italic: bool = False,
    mono_scale: float = 0.85,
    use_mono: bool = False,
) -> None:
    """Parse inline **bold**, *italic*, ***bold-italic***, and `code` tokens."""
    pos = 0
    for m in INLINE_TOKEN_RE.finditer(text):
        if m.start() > pos:
            plain = text[pos : m.start()]
            r = p.add_run(plain)
            set_run_font(r, FONT_SERIF, base_size, base_bold, base_italic)
        tok = m.group(0)
        if tok.startswith("***") and tok.endswith("***"):
            inner = tok[3:-3]
            add_inline_runs(
                p,
                inner,
                base_size=base_size,
                base_bold=True,
                base_italic=True,
                mono_scale=mono_scale,
                use_mono=use_mono,
            )
        elif tok.startswith("**") and tok.endswith("**"):
            inner = tok[2:-2]
            add_inline_runs(
                p,
                inner,
                base_size=base_size,
                base_bold=True,
                base_italic=base_italic,
                mono_scale=mono_scale,
                use_mono=use_mono,
            )
        elif tok.startswith("`") and tok.endswith("`"):
            inner = tok[1:-1]
            r = p.add_run(inner)
            if use_mono:
                set_run_font(
                    r,
                    FONT_MONO,
                    round(base_size * mono_scale, 1),
                    base_bold,
                    False,
                )
            else:
                set_run_font(r, FONT_SERIF, base_size, base_bold, base_italic)
        elif tok.startswith("*") and tok.endswith("*"):
            inner = tok[1:-1]
            add_inline_runs(
                p,
                inner,
                base_size=base_size,
                base_bold=base_bold,
                base_italic=True,
                mono_scale=mono_scale,
                use_mono=use_mono,
            )
        pos = m.end()
    if pos < len(text):
        r = p.add_run(text[pos:])
        set_run_font(r, FONT_SERIF, base_size, base_bold, base_italic)


def add_body_paragraph(
    doc: Document,
    text: str,
    first_line_dxa: int = 204,
    space_before_pt: float = 0,
    space_after_pt: float = 0,
    size_pt: float = 10.0,
    italic: bool = False,
    bold: bool = False,
    align=WD_ALIGN_PARAGRAPH.JUSTIFY,
) -> None:
    p = doc.add_paragraph()
    p.style = doc.styles["normal"]
    p.alignment = align
    pf = p.paragraph_format
    pf.first_line_indent = Twips(first_line_dxa) if first_line_dxa else Pt(0)
    pf.space_before = Pt(space_before_pt)
    pf.space_after = Pt(space_after_pt)
    pf.line_spacing = 1.0
    add_inline_runs(p, text, base_size=size_pt, base_bold=bold, base_italic=italic)


def add_equation_paragraph(doc: Document, formula: str, eq_num: str) -> None:
    """Add IEEE centered equation with right-aligned number (tab stops 2520/5040)."""
    p = doc.add_paragraph()
    p.style = doc.styles["normal"]
    pf = p.paragraph_format
    pf.space_before = Pt(4)
    pf.space_after = Pt(4)
    pf.first_line_indent = Pt(0)
    pf.line_spacing = 1.0
    pPr = p._p.get_or_add_pPr()
    tabs = OxmlElement("w:tabs")
    t_center = OxmlElement("w:tab")
    t_center.set(qn("w:val"), "center")
    t_center.set(qn("w:leader"), "none")
    t_center.set(qn("w:pos"), "2520")
    t_right = OxmlElement("w:tab")
    t_right.set(qn("w:val"), "right")
    t_right.set(qn("w:leader"), "none")
    t_right.set(qn("w:pos"), "5040")
    tabs.append(t_center)
    tabs.append(t_right)
    pPr.append(tabs)

    r_tab1 = p.add_run("\t")
    set_run_font(r_tab1, FONT_SERIF, 10.0, False, False)
    r_eq = p.add_run(formula.strip())
    set_run_font(r_eq, FONT_SERIF, 10.0, False, True)
    r_tab2 = p.add_run(f"\t({eq_num.strip()})")
    set_run_font(r_tab2, FONT_SERIF, 10.0, False, False)


def add_image_with_caption(
    doc: Document,
    img_id: str,
    rel_path: str,
    caption: str,
    repo_root: Path,
    img_scale: float = 1.0,
) -> None:
    """Embed image centered in column with crisp 8pt IEEE caption below."""
    img_path = repo_root / rel_path
    if not img_path.exists():
        raise FileNotFoundError(f"Missing image asset for {img_id}: {img_path}")

    with Image.open(img_path) as im:
        w_px, h_px = im.size
    target_w_in = IMAGE_WIDTH_OVERRIDES.get(img_id, DEFAULT_IMG_WIDTH_IN) * img_scale
    # Guard max height so no figure eats more than ~3.25*img_scale in of an IEEE column
    aspect = h_px / w_px
    max_h_in = 3.25 * img_scale
    if target_w_in * aspect > max_h_in:
        target_w_in = max_h_in / aspect

    p_img = doc.add_paragraph()
    p_img.style = doc.styles["normal"]
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf_img = p_img.paragraph_format
    pf_img.space_before = Pt(4)
    pf_img.space_after = Pt(0)
    pf_img.first_line_indent = Pt(0)
    pf_img.keep_with_next = True
    run_img = p_img.add_run()
    inline_shape = run_img.add_picture(str(img_path), width=Inches(target_w_in))
    # Replace internal filename metadata in pic:cNvPr with neutral figure ID
    for cnv in inline_shape._inline.iter(qn("pic:cNvPr")):
        cnv.set("name", img_id)

    p_cap = doc.add_paragraph()
    p_cap.style = doc.styles["normal"]
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf_cap = p_cap.paragraph_format
    pf_cap.space_before = Pt(3)
    pf_cap.space_after = Pt(6)
    pf_cap.first_line_indent = Pt(0)
    pf_cap.line_spacing = 1.0
    add_inline_runs(p_cap, caption.strip(), base_size=8.0, base_bold=False, base_italic=False)


def set_cell_borders(
    cell,
    top: Optional[Tuple[str, int, str]] = None,
    bottom: Optional[Tuple[str, int, str]] = None,
    left: Optional[Tuple[str, int, str]] = None,
    right: Optional[Tuple[str, int, str]] = None,
) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    existing = tcPr.find(qn("w:tcBorders"))
    if existing is not None:
        tcPr.remove(existing)
    tcBorders = OxmlElement("w:tcBorders")
    for side, spec in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        el = OxmlElement(f"w:{side}")
        if spec is None:
            el.set(qn("w:val"), "nil")
            el.set(qn("w:sz"), "0")
            el.set(qn("w:space"), "0")
            el.set(qn("w:color"), "000000")
        else:
            val, sz, color = spec
            el.set(qn("w:val"), val)
            el.set(qn("w:sz"), str(sz))
            el.set(qn("w:space"), "0")
            el.set(qn("w:color"), color)
        tcBorders.append(el)
    tcPr.append(tcBorders)


def set_cell_shading(cell, fill_hex: str) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    existing = tcPr.find(qn("w:shd"))
    if existing is not None:
        tcPr.remove(existing)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:fill="{fill_hex}"/>')
    tcPr.append(shd)


def set_cell_margins(cell, top: int = 36, bottom: int = 36, left: int = 64, right: int = 64) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    existing = tcPr.find(qn("w:tcMar"))
    if existing is not None:
        tcPr.remove(existing)
    tcMar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_cell_width_dxa(cell, width_dxa: int) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    existing = tcPr.find(qn("w:tcW"))
    if existing is not None:
        tcPr.remove(existing)
    tcW = OxmlElement("w:tcW")
    tcW.set(qn("w:w"), str(width_dxa))
    tcW.set(qn("w:type"), "dxa")
    tcPr.append(tcW)


def parse_md_table(lines: List[str]) -> Tuple[List[str], List[str], List[List[str]]]:
    """Parse a GitHub-flavored Markdown table into headers, alignments, and rows."""
    def split_row(raw: str) -> List[str]:
        s = raw.strip()
        if s.startswith("|"):
            s = s[1:]
        if s.endswith("|"):
            s = s[:-1]
        return [c.strip() for c in s.split("|")]

    headers = split_row(lines[0])
    sep_cells = split_row(lines[1])
    aligns: List[str] = []
    for sc in sep_cells:
        sc = sc.strip()
        if sc.startswith(":") and sc.endswith(":"):
            aligns.append("center")
        elif sc.endswith(":"):
            aligns.append("right")
        else:
            aligns.append("left")
    rows = [split_row(line) for line in lines[2:]]
    return headers, aligns, rows


def add_table_caption(doc: Document, roman: str, title: str) -> None:
    """Two-line IEEE centered table caption matching template."""
    p1 = doc.add_paragraph()
    p1.style = doc.styles["normal"]
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.space_before = Pt(8)
    p1.paragraph_format.space_after = Pt(0)
    p1.paragraph_format.keep_with_next = True
    r1 = p1.add_run(f"TABEL {roman.upper()}")
    set_run_font(r1, FONT_SERIF, 8.0, False, False)

    p2 = doc.add_paragraph()
    p2.style = doc.styles["normal"]
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(4)
    p2.paragraph_format.keep_with_next = True
    r2 = p2.add_run(title.strip())
    set_run_font(r2, FONT_SERIF, 8.0, False, False, small_caps=True)


def add_ieee_table(
    doc: Document,
    headers: List[str],
    aligns: List[str],
    rows: List[List[str]],
    col_widths_dxa: List[int],
    font_size_pt: float = 8.0,
    boxed: bool = False,
) -> None:
    """Create a crisp IEEE table with fixed layout, shading, and horizontal rules."""
    total_w = sum(col_widths_dxa)
    n_cols = len(headers)
    table = doc.add_table(rows=1 + len(rows), cols=n_cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    tbl = table._tbl
    tblPr = tbl.tblPr
    for tag in ("w:tblW", "w:tblLayout", "w:tblBorders"):
        old = tblPr.find(qn(tag))
        if old is not None:
            tblPr.remove(old)

    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(total_w))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)

    tblLayout = OxmlElement("w:tblLayout")
    tblLayout.set(qn("w:type"), "fixed")
    tblPr.append(tblLayout)

    tblBorders = OxmlElement("w:tblBorders")
    side_specs = {
        "top": ("single", 4, "000000"),
        "bottom": ("single", 4, "000000"),
        "left": ("single", 4, "000000") if boxed else ("nil", 0, "000000"),
        "right": ("single", 4, "000000") if boxed else ("nil", 0, "000000"),
        "insideH": ("single", 4, "000000"),
        "insideV": ("single", 4, "000000") if boxed else ("nil", 0, "000000"),
    }
    for side, (val, sz, color) in side_specs.items():
        b = OxmlElement(f"w:{side}")
        b.set(qn("w:val"), val)
        b.set(qn("w:sz"), str(sz))
        b.set(qn("w:space"), "0")
        b.set(qn("w:color"), color)
        tblBorders.append(b)
    tblPr.append(tblBorders)

    # Rebuild tblGrid accurately
    old_grid = tbl.find(qn("w:tblGrid"))
    if old_grid is not None:
        tbl.remove(old_grid)
    tblGrid = OxmlElement("w:tblGrid")
    for w in col_widths_dxa:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(w))
        tblGrid.append(gc)
    tblPr.addnext(tblGrid)

    align_map = {
        "left": WD_ALIGN_PARAGRAPH.LEFT,
        "center": WD_ALIGN_PARAGRAPH.CENTER,
        "right": WD_ALIGN_PARAGRAPH.RIGHT,
    }

    # Header row
    hdr_row = table.rows[0]
    trPr = hdr_row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))
    trPr.append(OxmlElement("w:cantSplit"))
    for c_idx, h_text in enumerate(headers):
        cell = hdr_row.cells[c_idx]
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_width_dxa(cell, col_widths_dxa[c_idx])
        set_cell_shading(cell, "F2F2F2")
        set_cell_margins(cell, top=40, bottom=40, left=80, right=80)
        set_cell_borders(
            cell,
            top=("single", 4, "000000"),
            bottom=("single", 4, "000000"),
            left=("single", 4, "000000") if boxed else None,
            right=("single", 4, "000000") if boxed else None,
        )
        p = cell.paragraphs[0]
        p.style = doc.styles["normal"]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.keep_with_next = True
        add_inline_runs(p, h_text, base_size=font_size_pt, base_bold=True, base_italic=False, mono_scale=0.9)

    # Data rows
    for r_idx, row_vals in enumerate(rows):
        tr = table.rows[r_idx + 1]
        r_trPr = tr._tr.get_or_add_trPr()
        r_trPr.append(OxmlElement("w:cantSplit"))
        is_last = r_idx == len(rows) - 1
        for c_idx in range(n_cols):
            val = row_vals[c_idx] if c_idx < len(row_vals) else ""
            cell = tr.cells[c_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_width_dxa(cell, col_widths_dxa[c_idx])
            set_cell_margins(cell, top=40, bottom=40, left=80, right=80)
            set_cell_borders(
                cell,
                top=("single", 4, "000000"),
                bottom=("single", 4, "000000"),
                left=("single", 4, "000000") if boxed else None,
                right=("single", 4, "000000") if boxed else None,
            )
            p = cell.paragraphs[0]
            p.style = doc.styles["normal"]
            p.alignment = align_map.get(aligns[c_idx], WD_ALIGN_PARAGRAPH.LEFT)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            if not is_last:
                p.paragraph_format.keep_with_next = True
            add_inline_runs(p, val, base_size=font_size_pt, base_bold=False, base_italic=False, mono_scale=0.9)


def add_reference_paragraph(doc: Document, ref_num: str, ref_body: str) -> None:
    """IEEE 8pt hanging-indent reference entry matching template."""
    p = doc.add_paragraph()
    p.style = doc.styles["normal"]
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.left_indent = Twips(360)
    pf.first_line_indent = Twips(-360)
    pf.space_before = Pt(0)
    pf.space_after = Pt(2)
    pf.line_spacing = 1.0
    pPr = p._p.get_or_add_pPr()
    tabs = OxmlElement("w:tabs")
    tb = OxmlElement("w:tab")
    tb.set(qn("w:val"), "left")
    tb.set(qn("w:leader"), "none")
    tb.set(qn("w:pos"), "360")
    tabs.append(tb)
    pPr.append(tabs)

    r_num = p.add_run(f"[{ref_num}]\t")
    set_run_font(r_num, FONT_SERIF, 8.0, False, False)
    add_inline_runs(p, ref_body.strip(), base_size=8.0, base_bold=False, base_italic=False, mono_scale=0.9)


def add_list_item(doc: Document, marker: str, text: str) -> None:
    """Compact hanging-indent numbered or bulleted list item."""
    p = doc.add_paragraph()
    p.style = doc.styles["normal"]
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.left_indent = Twips(260)
    pf.first_line_indent = Twips(-160)
    pf.space_before = Pt(1)
    pf.space_after = Pt(1.5)
    pf.line_spacing = 1.0
    r_m = p.add_run(f"{marker} ")
    set_run_font(r_m, FONT_SERIF, 10.0, False, False)
    add_inline_runs(p, text, base_size=10.0)


def parse_front_and_body(md_text: str) -> Tuple[List[str], List[str], List[str]]:
    """Split markdown into (header_sec0, ieee_sec1, lampiran_sec2) line lists."""
    lines = md_text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    idx_sec1 = None
    idx_sec2 = None
    for i, line in enumerate(lines):
        s = line.strip()
        if idx_sec1 is None and (
            re.match(r"^\*{1,3}Abstrak\b", s) or s.startswith("## I.")
        ):
            idx_sec1 = i
        if idx_sec2 is None and re.match(r"^##\s+Lampiran\b", s, re.IGNORECASE):
            idx_sec2 = i
    if idx_sec1 is None or idx_sec2 is None:
        raise ValueError(
            "Input markdown must contain Abstrak/## I. and ## Lampiran markers."
        )
    return lines[:idx_sec1], lines[idx_sec1:idx_sec2], lines[idx_sec2:]


def render_header_section(doc: Document, lines: List[str]) -> None:
    """Render single-column IEEE title/author/affiliation/email block."""
    non_empty = [ln.strip() for ln in lines if ln.strip() and not ln.strip().startswith("---")]
    for i, s in enumerate(non_empty):
        p = doc.add_paragraph()
        p.style = doc.styles["normal"]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf = p.paragraph_format
        pf.first_line_indent = Pt(0)
        pf.line_spacing = 1.0

        if s.startswith("# "):
            title = s[2:].strip()
            pf.space_before = Pt(0)
            pf.space_after = Pt(10)
            add_inline_runs(p, title, base_size=24.0, base_bold=False, base_italic=False)
        elif "Kelompok" in s or "Program Studi" in s:
            pf.space_before = Pt(3 if "Kelompok" in s else 0)
            pf.space_after = Pt(0)
            add_inline_runs(p, s, base_size=10.0, base_bold=False, base_italic=True)
        elif "@" in s:
            pf.space_before = Pt(0)
            pf.space_after = Pt(12)
            add_inline_runs(p, s, base_size=10.0, base_bold=False, base_italic=False)
        else:
            pf.space_before = Pt(0)
            pf.space_after = Pt(0)
            add_inline_runs(p, s, base_size=11.0, base_bold=False, base_italic=False)


def render_blocks(
    doc: Document,
    lines: List[str],
    repo_root: Path,
    in_lampiran: bool = False,
    img_scale: float = 1.0,
) -> None:
    """Render markdown blocks for Section 1 (2-col IEEE) or Section 2 (Lampiran)."""
    i = 0
    n = len(lines)
    in_refs = False
    pending_table_roman: Optional[str] = None
    last_was_heading = False

    while i < n:
        raw = lines[i]
        s = raw.strip()

        if not s or s == "---":
            i += 1
            continue

        # HTML comment skip
        if s.startswith("<!--") and s.endswith("-->"):
            i += 1
            continue

        # Section H1 (## ...)
        if s.startswith("## "):
            heading = s[3:].strip()
            in_refs = heading.lower().startswith("referensi")
            p = doc.add_paragraph(style=doc.styles["Heading 1"])
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(0 if in_lampiran else 10)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(heading)
            set_run_font(r, FONT_SERIF, 10.0, False, False, small_caps=True)
            last_was_heading = True
            i += 1
            continue

        # Subsection H2 (### ...)
        if s.startswith("### "):
            heading = s[4:].strip()
            if in_lampiran:
                is_lampiran_a = heading.startswith("A.") or last_was_heading
                p = doc.add_paragraph()
                p.style = doc.styles["normal"]
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.space_before = Pt(6 if is_lampiran_a else 10)
                p.paragraph_format.space_after = Pt(4)
                p.paragraph_format.first_line_indent = Pt(0)
                p.paragraph_format.keep_with_next = True
                r = p.add_run(heading)
                set_run_font(r, FONT_SERIF, 10.0, False, True)
            else:
                p = doc.add_paragraph(style=doc.styles["Heading 2"])
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.space_before = Pt(6)
                p.paragraph_format.space_after = Pt(3)
                p.paragraph_format.keep_with_next = True
                r = p.add_run(heading)
                set_run_font(r, FONT_SERIF, 10.0, False, True)
            last_was_heading = True
            i += 1
            continue

        # Abstrak / Kata kunci
        if re.match(r"^\*{1,3}(Abstrak|Kata kunci)\b", s):
            p = doc.add_paragraph()
            p.style = doc.styles["normal"]
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            pf = p.paragraph_format
            pf.first_line_indent = Twips(204)
            pf.space_before = Pt(0)
            pf.space_after = Pt(4)
            pf.line_spacing = 1.0
            # Expect "***Abstrak***—body" or "**Abstrak**—body" or "**Abstrak—**body"
            m_ak = re.match(r"^\*{1,3}(Abstrak|Kata kunci)(—)?\*{1,3}(—)?\s*(.+)$", s)
            if m_ak:
                label = m_ak.group(1)
                body = m_ak.group(4)
                r_lbl = p.add_run(f"{label}—")
                set_run_font(r_lbl, FONT_SERIF, 9.0, True, True)
                add_inline_runs(p, body, base_size=9.0, base_bold=True, base_italic=False)
            else:
                add_inline_runs(p, s, base_size=9.0, base_bold=True, base_italic=False)
            last_was_heading = False
            i += 1
            continue

        # Image marker [[IMG:id|path|caption]]
        m_img = IMG_MARKER_RE.match(s)
        if m_img:
            add_image_with_caption(
                doc,
                m_img.group(1).strip(),
                m_img.group(2).strip(),
                m_img.group(3).strip(),
                repo_root,
                img_scale=img_scale,
            )
            last_was_heading = False
            i += 1
            continue

        # Explicit equation marker [[EQ:num|formula]]
        m_eq = EQ_MARKER_RE.match(s)
        if m_eq:
            add_equation_paragraph(doc, m_eq.group(2).strip(), m_eq.group(1).strip())
            last_was_heading = False
            i += 1
            continue

        # Plain equation line: "Throughput = D / t   (1)"
        m_eqp = EQ_PLAIN_RE.match(s)
        if m_eqp:
            add_equation_paragraph(doc, m_eqp.group(1).strip(), m_eqp.group(2).strip())
            last_was_heading = False
            i += 1
            continue

        # Table title "**Tabel I. ...**"
        m_tt = TABLE_TITLE_RE.match(s)
        if m_tt:
            roman = m_tt.group(1).split()[-1].upper()
            title = m_tt.group(2).strip()
            add_table_caption(doc, roman, title)
            pending_table_roman = roman
            last_was_heading = False
            i += 1
            continue

        # Markdown table block
        if s.startswith("|") and i + 1 < n and lines[i + 1].strip().startswith("|"):
            tbl_lines: List[str] = []
            while i < n and lines[i].strip().startswith("|"):
                tbl_lines.append(lines[i])
                i += 1
            headers, aligns, rows = parse_md_table(tbl_lines)
            if in_lampiran:
                widths = TABLE_COL_WIDTHS["LAMPIRAN_A"]
            elif pending_table_roman == "III" and len(headers) == 6:
                widths = TABLE_COL_WIDTHS["III_6"]
            elif pending_table_roman in TABLE_COL_WIDTHS and len(headers) == len(TABLE_COL_WIDTHS[pending_table_roman]):
                widths = TABLE_COL_WIDTHS[pending_table_roman]
            else:
                n_cols = len(headers)
                total = SINGLE_WIDTH_DXA if in_lampiran else 5040
                widths = [total // n_cols] * n_cols
            add_ieee_table(doc, headers, aligns, rows, widths, font_size_pt=8.0, boxed=False)
            pending_table_roman = None
            last_was_heading = False
            continue

        # Table note (*Catatan: ...*)
        if s.startswith("*Catatan:") or s.startswith("*Sumber:"):
            p = doc.add_paragraph()
            p.style = doc.styles["normal"]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.first_line_indent = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            add_inline_runs(p, s, base_size=7.5, base_bold=False, base_italic=False)
            last_was_heading = False
            i += 1
            continue

        # References section entries
        if in_refs:
            m_ref = REF_LINE_RE.match(s)
            if m_ref:
                add_reference_paragraph(doc, m_ref.group(1), m_ref.group(2))
                last_was_heading = False
                i += 1
                continue

        # Ordered list item ("1. ...", "2. ...")
        m_ol = re.match(r"^(\d+\.)\s+(.+)$", s)
        if m_ol and not in_refs:
            add_list_item(doc, m_ol.group(1), m_ol.group(2))
            last_was_heading = False
            i += 1
            continue

        # Bullet list item ("- ...", "* ...")
        m_ul = re.match(r"^[-*]\s+(.+)$", s)
        if m_ul and not in_refs:
            add_list_item(doc, "\u2022", m_ul.group(1))
            last_was_heading = False
            i += 1
            continue

        # Default body paragraph
        add_body_paragraph(
            doc,
            s,
            first_line_dxa=204,
            space_before_pt=0,
            space_after_pt=0,
            size_pt=10.0,
        )
        last_was_heading = False
        i += 1


def audit_output_docx(docx_path: Path, check_clean: bool = False) -> List[str]:
    """Run automated XML/text hygiene checks on generated .docx."""
    import xml.etree.ElementTree as ET

    issues: List[str] = []
    with zipfile.ZipFile(docx_path, "r") as z:
        doc_xml = z.read("word/document.xml").decode("utf-8")
    if "Gungsuh" in doc_xml:
        issues.append("Found stray Gungsuh font in word/document.xml")
    sect_count = doc_xml.count("<w:sectPr")
    if sect_count != 3:
        issues.append(f"Expected 3 <w:sectPr> elements, found {sect_count}")
    if "[@" in doc_xml:
        issues.append("Unresolved [@citation] marker found in output DOCX")
    if "[[IMG:" in doc_xml:
        issues.append("Unresolved [[IMG:...]] marker found in output DOCX")
    if "[[EQ:" in doc_xml:
        issues.append("Unresolved [[EQ:...]] marker found in output DOCX")
    if "[CEK DI VM]" in doc_xml:
        issues.append("Unresolved [CEK DI VM] placeholder found in output DOCX")
    if "**" in doc_xml:
        issues.append("Stray '**' markdown delimiter found in output DOCX")
    if "`" in doc_xml:
        issues.append("Stray backtick '`' markdown delimiter found in output DOCX")

    if check_clean:
        if "courier new" in doc_xml.lower():
            issues.append("Found stray Courier New font in word/document.xml")
        if "gungsuh" in doc_xml.lower() and "Gungsuh" not in doc_xml:
            issues.append("Found stray Gungsuh (case-insensitive) in word/document.xml")

        # Reconstruct full paragraph text so split <w:t> runs cannot evade checks
        ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
        root = ET.fromstring(doc_xml)
        full_text = "\n".join(
            "".join(t.text or "" for t in p.findall(".//w:t", ns))
            for p in root.findall(".//w:p", ns)
        )
        clean_forbidden = [
            "github.com",
            ".py",
            ".sh",
            ".csv",
            "/opt/",
            "results/",
            "scripts/",
            "topology/",
            "bg_traffic",
            "link_failure",
            "Peran sementara",
        ]
        full_text_lower = full_text.lower()
        doc_xml_lower = doc_xml.lower()
        for token in clean_forbidden:
            tok_l = token.lower()
            if tok_l in full_text_lower or tok_l in doc_xml_lower:
                issues.append(f"Found forbidden clean-gate token '{token}' in word/document.xml")
    return issues


def build_docx(
    template_path: Path,
    input_md: Path,
    output_docx: Path,
    repo_root: Path,
    img_scale: float = 1.0,
    check_clean: bool = False,
) -> None:
    if not template_path.exists():
        raise FileNotFoundError(f"Template not found: {template_path}")
    if not input_md.exists():
        raise FileNotFoundError(f"Input markdown not found: {input_md}")

    # Copy template read-only to destination first
    output_docx.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(template_path, output_docx)

    doc = Document(str(output_docx))
    configure_styles(doc)
    clear_document_body(doc)

    md_text = input_md.read_text(encoding="utf-8")
    sec0_lines, sec1_lines, sec2_lines = parse_front_and_body(md_text)

    # Section 0: single-column header (title, authors, affiliation, email)
    render_header_section(doc, sec0_lines)
    add_section_break_after_last_paragraph(doc, num_cols=1, page_num_start=1)

    # Section 1: 2-column continuous IEEE body (Abstrak .. Referensi)
    render_blocks(doc, sec1_lines, repo_root=repo_root, in_lampiran=False, img_scale=img_scale)
    add_section_break_after_last_paragraph(doc, num_cols=2, start_type="continuous")

    # Section 2: single-column nextPage Lampiran A-C
    render_blocks(doc, sec2_lines, repo_root=repo_root, in_lampiran=True, img_scale=img_scale)
    final_sect = doc.element.body.find(qn("w:sectPr"))
    if final_sect is not None:
        apply_sect_props(final_sect, num_cols=1, start_type="nextPage")

    doc.save(str(output_docx))

    issues = audit_output_docx(output_docx, check_clean=check_clean)
    print(f"Built: {output_docx} ({output_docx.stat().st_size:,} bytes)")
    if issues:
        print("AUDIT WARNINGS:")
        for iss in issues:
            print(f"  - {iss}")
        sys.exit(2)
    gate_msg = ", clean-gate=ON" if check_clean else ""
    print(f"AUDIT: 0 issues (3 sectPr, 0 Gungsuh, 0 stray markdown/markers{gate_msg})")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build IEEE SDN paper DOCX from Markdown.")
    parser.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--repo-root", type=Path, default=REPO_ROOT)
    parser.add_argument(
        "--img-scale",
        type=float,
        default=1.0,
        help="Proportional scale factor applied to all embedded figure widths (default 1.0).",
    )
    parser.add_argument(
        "--check-clean",
        action="store_true",
        default=False,
        help="Enforce strict analytical clean gate (0 Courier New, 0 paths/filenames/github/snake_case).",
    )
    args = parser.parse_args()
    build_docx(
        args.template,
        args.input,
        args.output,
        args.repo_root,
        img_scale=args.img_scale,
        check_clean=args.check_clean,
    )


if __name__ == "__main__":
    main()
