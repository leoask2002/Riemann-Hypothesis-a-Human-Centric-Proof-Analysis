"""Build the fifth edition's searchable source folios from the authenticated original archive.

Run with Python, ReportLab, pypdf and pypdfium2. Font discovery uses Windows Fonts by default.
Set FOLIO_FONT_DIR to a directory containing equivalent copies of the named faces.
The JSON page indices are zero-based within this PDF, and line_y values are PDF
points measured from the bottom. Rendered continuation rows preserve source order.
"""
from __future__ import annotations

from collections import defaultdict
from contextlib import ExitStack
from dataclasses import dataclass
from functools import lru_cache
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import sys
from urllib.parse import unquote
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from pypdf import PdfReader
import pypdfium2 as pdfium
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics, ttfonts
from reportlab.pdfgen.canvas import Canvas

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "analysis"))
import audit_source

OUT = HERE / ".build/folios"
PIN = "40e56bab026552e089d7afcfeff08d2defb9c005"
URL = re.compile(r"https://github\.com/leanprover-community/riemann-hypothesis/"
                 rf"(?:blob|raw)/{PIN}/(src/[^)\s#>?]*?\.lean)"
                 r"(?:#L(\d+)(?:-L?(\d+))?)?")
WIDTH, HEIGHT = A4
LEFT, RIGHT = 38, WIDTH - 34
TEXT_X, FIRST_Y, ROW_STEP, MAX_ROWS = 75, HEIGHT - 97, 11.6, 61
CODE_SIZE, DIR_ROWS = 8.4, 18
INK, MUTED, RULE = [colors.HexColor(v) for v in ("#182729", "#4B6260", "#BDCCC6")]
FONT_DIR = Path(os.environ.get("FOLIO_FONT_DIR", Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"))


def discover():
    found = defaultdict(set)
    found["src/Main.lean"]
    found["src/Statements.lean"]
    for doc in sorted(HERE.glob("*.md")):
        for match in URL.finditer(doc.read_text(encoding="utf-8")):
            path, first, last = match.groups()
            path = unquote(path)
            found[path].update(int(i) for i in (first, last) if i)
    return dict(sorted(found.items()))


def gather(wanted):
    result = {}
    with ExitStack() as stack:
        handles, _ = audit_source.authenticated_parts(ROOT / "analysis/data", stack)
        for path, data in audit_source.regular_members(handles):
            key = path.removeprefix("lean/")
            if key in wanted:
                if key in result:
                    raise ValueError("Repeated archive member " + key)
                result[key] = data
    missing = wanted.keys() - result.keys()
    if missing:
        raise KeyError(f"Missing original sources: {sorted(missing)}")
    return result


def load_fonts():
    # ReportLab's current CMap writer emits code points as hex integers. PDF
    # ToUnicode uses UTF-16BE, so supplementary characters require two units.
    make_cmap = ttfonts.makeToUnicodeCMap

    def unicode_cmap(name, subset):
        result = make_cmap(name, subset)
        for i, cp in enumerate(subset):
            if cp > 0xFFFF:
                origin = "<%02X> <%04X>" % (i, cp)
                mapped = chr(cp).encode("utf-16-be").hex().upper()
                result = result.replace(origin, f"<{i:02X}> <{mapped}>")
        return result

    ttfonts.makeToUnicodeCMap = unicode_cmap
    for name, file, face in [
        ("Mono", "consola.ttf", 0), ("Math", "cambria.ttc", 1),
        ("Symbols", "seguisym.ttf", 0), ("Sans", "segoeui.ttf", 0),
        ("SansBold", "segoeuib.ttf", 0), ("Text", "arial.ttf", 0),
    ]:
        pdfmetrics.registerFont(ttfonts.TTFont(name, str(FONT_DIR / file), subfontIndex=face))


@lru_cache(maxsize=None)
def glyph(c):
    for name in ("Mono", "Math", "Symbols", "Sans", "Text"):
        face = pdfmetrics.getFont(name).face
        if face.charToGlyph.get(ord(c), 0):
            return name, pdfmetrics.stringWidth(c, name, CODE_SIZE)
    raise ValueError(f"No source font covers U+{ord(c):04X} ({c!a})")


def wrap_line(line):
    """Return an exact partition of the display line, measured in PDF points."""
    if not line:
        return [""]
    pieces, start = [], 0
    while start < len(line):
        available = RIGHT - TEXT_X - (8 if pieces else 0) - 2
        end, width, break_at = start, 0.0, None
        while end < len(line):
            advance = glyph(line[end])[1]
            if width + advance > available:
                break
            width += advance
            end += 1
            if width >= available * .70 and line[end-1].isspace():
                break_at = end
        if end < len(line) and break_at is not None:
            end = break_at
        if end == start:
            raise ValueError("Single glyph larger than the code pane")
        pieces.append(line[start:end])
        start = end
    if "".join(pieces) != line:
        raise AssertionError("Line wrapping changed source text")
    return pieces


@dataclass
class Module:
    path: str
    raw: bytes
    lines: list[str]
    pages: list[list[tuple[int, int, str]]]
    index: int
    first: int = 0


def layout(data, wanted):
    modules = []
    for index, path in enumerate(wanted):
        raw = data[path]
        lines = raw.decode("utf-8").split("\n")
        if lines[-1] == "":
            lines.pop()
        lines = [s.removesuffix("\r") for s in lines]
        if not lines or any(i < 1 or i > len(lines) for i in wanted[path]):
            raise ValueError(f"Invalid citation in {path}: {sorted(wanted[path])}; {len(lines)} lines")
        rows = []
        for i, source in enumerate(lines, 1):
            display = source.expandtabs(4)
            rows.extend((i, part, s) for part, s in enumerate(wrap_line(display)))
        pages = [rows[j:j + MAX_ROWS] for j in range(0, len(rows), MAX_ROWS)]
        modules.append(Module(path, raw, lines, pages, index))
    next_page = (len(modules) + DIR_ROWS - 1) // DIR_ROWS
    for m in modules:
        m.first = next_page
        next_page += len(m.pages)
    return modules


def text(c, x, y, phrase, face="Sans", size=9, color=INK):
    c.setFillColor(color)
    c.setFont(face, size)
    c.drawString(x, y, phrase)


def path_rows(s, size, width):
    """Keep full paths readable, wrapping at slashes whenever possible."""
    rows, row = [], ""
    for piece in re.findall(r"[^/]+/?", s):
        if row and pdfmetrics.stringWidth(row + piece, "Sans", size) > width:
            rows.append(row)
            row = ""
        row += piece
    if row:
        rows.append(row)
    if any(pdfmetrics.stringWidth(row, "Sans", size) > width for row in rows):
        raise ValueError("Unwrapppable path component " + s)
    return rows


def frame(c, index, descriptor):
    c.setStrokeColor(RULE)
    c.setLineWidth(.55)
    c.line(LEFT, 33, RIGHT, 33)
    text(c, LEFT, 20, descriptor, size=7.2, color=MUTED)
    c.setFillColor(INK)
    c.setFont("SansBold", 8.4)
    c.drawRightString(RIGHT, 19, f"S{index + 1}")


def directory(c, modules):
    dir_pages = modules[0].first
    for index in range(dir_pages):
        c.bookmarkPage(f"directory-{index}")
        if index == 0:
            c.addOutlineEntry("Source folios and module directory", "directory-0", 0)
        text(c, LEFT, HEIGHT - 38, "SOURCE FOLIOS", "SansBold", 8.3, MUTED)
        text(c, LEFT, HEIGHT - 65, "Directory of cited Lean modules", "SansBold", 20)
        text(c, LEFT, HEIGHT - 82, f"{len(modules)} complete modules  /  original release {PIN[:12]}  /  line references use the original numbering", size=8.2)
        y = HEIGHT - 113
        for m in modules[index * DIR_ROWS:(index + 1) * DIR_ROWS]:
            label = f"S{m.first + 1}" if len(m.pages) == 1 else f"S{m.first + 1}–S{m.first + len(m.pages)}"
            text(c, LEFT, y, Path(m.path).name, "SansBold", 9.1)
            c.setFont("Sans", 8.3)
            c.drawRightString(RIGHT, y, label)
            rows = path_rows(m.path, 6.8, RIGHT - LEFT)
            if len(rows) > 2:
                raise ValueError("Directory path requires a third line " + m.path)
            for j, part in enumerate(rows):
                text(c, LEFT, y - 11 - 8 * j, part, size=6.8, color=MUTED)
            c.linkRect("", f"module-{m.index}", (LEFT, y - 22, RIGHT, y + 9), relative=0, thickness=0)
            y -= 37.8
        frame(c, index, "Directory  /  Select a module to open its first source page.")
        c.showPage()


def code_line(c, s, x, y):
    if not s:
        return
    t = c.beginText(x, y)
    t.setFillColor(INK)
    start, face = 0, glyph(s[0])[0]
    for n in range(1, len(s) + 1):
        next_face = glyph(s[n])[0] if n < len(s) else None
        if face != next_face:
            t.setFont(face, CODE_SIZE)
            t.textOut(s[start:n])
            start, face = n, next_face
    if t.getX() > RIGHT + .02:
        raise AssertionError(f"Source line exceeds page width at {t.getX()}")
    c.drawText(t)


def source_pages(c, modules):
    mapping, positions, metadata = {}, {}, []
    for m in modules:
        mapping[m.path], positions[m.path] = m.first, round(HEIGHT - 29, 2)
        for j, rows in enumerate(m.pages):
            page = m.first + j
            if j == 0:
                c.bookmarkPage(f"module-{m.index}")
                c.addOutlineEntry(m.path, f"module-{m.index}", 1)
            text(c, LEFT, HEIGHT - 29, f"ORIGINAL LEAN SOURCE  /  {m.index + 1} OF {len(modules)}", "SansBold", 7.6, MUTED)
            text(c, LEFT, HEIGHT - 48, Path(m.path).name, "SansBold", 13)
            path_parts = path_rows(m.path, 7.2, RIGHT - LEFT)
            if len(path_parts) > 2:
                raise ValueError("Source header path too long " + m.path)
            for k, part in enumerate(path_parts):
                text(c, LEFT, HEIGHT - 63 - 9 * k, part, size=7.2, color=MUTED)
            c.setStrokeColor(RULE)
            c.line(LEFT, HEIGHT - 79, RIGHT, HEIGHT - 79)
            for k, (lineno, continuation, s) in enumerate(rows):
                y = FIRST_Y - k * ROW_STEP
                if y < 39:
                    raise AssertionError("Code overlaps footer")
                if continuation == 0:
                    key = f"{m.path}#L{lineno}"
                    if key in mapping:
                        raise AssertionError(f"Duplicate source line {key}")
                    mapping[key], positions[key] = page, round(y + CODE_SIZE + 2, 2)
                c.setFillColor(MUTED)
                c.setFont("Mono", 7.3)
                c.drawRightString(TEXT_X - 9, y, str(lineno) if not continuation else "·")
                code_line(c, s, TEXT_X + (8 if continuation else 0), y)
            frame(c, page, f"Original lines {rows[0][0]}–{rows[-1][0]} of {len(m.lines)}  /  A dot in the margin continues the preceding line.")
            c.showPage()
        metadata.append(dict(path=m.path, source_lines=len(m.lines), bytes=len(m.raw),
                             sha256=sha256(m.raw).hexdigest(), first_page_index=m.first,
                             last_page_index=m.first + len(m.pages) - 1))
    assert len(mapping) == sum(1 + len(m.lines) for m in modules)
    return mapping, positions, metadata


def sources_zip(modules):
    with ZipFile(OUT / "sources.zip", "w", compression=ZIP_DEFLATED) as z:
        for m in modules:
            info = ZipInfo(m.path, (1980, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            z.writestr(info, m.raw)
    with ZipFile(OUT / "sources.zip") as z:
        assert not z.testzip() and all(z.read(m.path) == m.raw for m in modules)


def check_text_and_render(pdf, modules):
    """Read every printed code pane with an independent PDF text engine."""
    sample_glyphs, sample_wraps = (-1, 0), (-1, 0)
    qa = OUT / "qa"
    qa.mkdir(exist_ok=True)
    strip_layout_spaces = lambda s: re.sub(r"\s+", "", s)
    with pdfium.PdfDocument(pdf) as doc:
        for m in modules:
            for j, rows in enumerate(m.pages):
                index = m.first + j
                page = doc[index]
                textpage = page.get_textpage()
                extracted = textpage.get_text_bounded(TEXT_X - 1, 39, RIGHT + 1, FIRST_Y + 11)
                textpage.close()
                page.close()
                expected = "".join(chunk for _, _, chunk in rows)
                if strip_layout_spaces(extracted) != strip_layout_spaces(expected):
                    raise ValueError(f"PDF text and source disagree on S{index + 1}: {m.path}")
                unusual = {ord(c) for c in expected if ord(c) > 127}
                score = len(unusual) + 100 * sum(v > 65535 for v in unusual)
                sample_glyphs = max(sample_glyphs, (score, index))
                sample_wraps = max(sample_wraps, (max(part for _, part, _ in rows), index))
        for index in sorted({0, sample_glyphs[1], sample_wraps[1], len(doc) - 1}):
            page = doc[index]
            bitmap = page.render(scale=1.55)
            bitmap.to_pil().save(qa / f"folio-S{index + 1}.png")
            bitmap.close()
            page.close()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    wanted = discover()
    data = gather(wanted)
    load_fonts()
    modules = layout(data, wanted)
    total = modules[-1].first + len(modules[-1].pages)
    print(f"Rendering {len(modules)} modules, {sum(len(m.lines) for m in modules):,} physical lines, {total:,} pages", flush=True)
    pdf = OUT / "source-folios.pdf"
    c = Canvas(str(pdf), pagesize=A4, pageCompression=1, invariant=1)
    c.setTitle("Source folios | The complete Lean modules cited in the fifth edition")
    c.setAuthor("Proof comprehension project")
    c.addPageLabel(0, style="ARABIC", start=1, prefix="S")
    directory(c, modules)
    page_index, line_y, metadata = source_pages(c, modules)
    c.save()
    sources_zip(modules)
    reader = PdfReader(pdf)
    if len(reader.pages) != total:
        raise AssertionError("PDF physical page count disagrees with the source map")
    if reader.page_labels != [f"S{i + 1}" for i in range(total)]:
        raise AssertionError("Unexpected PDF folio labels")
    for m in modules:
        for i in (1, len(m.lines), *wanted[m.path]):
            if not m.first <= page_index[f"{m.path}#L{i}"] <= m.first + len(m.pages) - 1:
                raise AssertionError(f"Line mapping outside its module: {m.path}#{i}")
    check_text_and_render(pdf, modules)
    out = dict(pin=PIN, archive_sha256=audit_source.ARCHIVE_HASH, page_count=total,
               physical_source_lines=sum(m["source_lines"] for m in metadata),
               directory_pages=modules[0].first, modules=metadata,
               page_index=page_index, line_y=line_y)
    (OUT / "source-locations.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Verified {len(page_index):,} module and line anchors. {pdf.stat().st_size:,} PDF bytes.", flush=True)


if __name__ == "__main__":
    main()
