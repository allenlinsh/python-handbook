# /// script
# requires-python = ">=3.10"
# dependencies = ["reportlab==5.1.3"]
# ///
"""Rebuild the numbered PDFs with uv run slides/build.py."""

import json
from pathlib import Path
from xml.sax.saxutils import escape

import reportlab
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph


HERE = Path(__file__).resolve().parent
WIDTH, HEIGHT = 960, 540
MARGIN = 55
COLUMN = WIDTH - 2 * MARGIN
INK = HexColor("#142536")
BLUE = HexColor("#185e99")
MUTED = HexColor("#43596d")
PALE = HexColor("#eaf3fa")
RULE = HexColor("#c4d3de")
FONTS = Path(reportlab.__file__).parent / "fonts"
for font, filename in [("Vera", "Vera.ttf"), ("VeraBold", "VeraBd.ttf")]:
    pdfmetrics.registerFont(TTFont(font, FONTS / filename))


class DoesNotFit(ValueError):
    pass


def paragraph(value, width, size, font="Vera", color=INK, spacing=1.33):
    glyphs = pdfmetrics.getFont(font).face.charToGlyph
    missing = {c for c in value if not c.isspace() and ord(c) not in glyphs}
    if missing:
        raise ValueError(f"Unsupported characters in {value!r}: {missing}")
    style = ParagraphStyle("slide", fontName=font, fontSize=size, textColor=color,
                           leading=size * spacing, splitLongWords=False)
    text = escape(value).replace("\n", "<br/>")
    item = Paragraph(text, style)
    item.wrap(width, HEIGHT)
    spaces = (line[0] for line in item.blPara.lines) if item.blPara.kind == 0 else (
        line.extraSpace for line in item.blPara.lines
    )
    if any(space < -0.1 for space in spaces):
        raise DoesNotFit(f"Text too wide: {value}")
    return item


def draw_text(canvas, item, x, top):
    bottom = top - item.height
    if canvas:
        item.drawOn(canvas, x, bottom)
    return bottom


def rule(canvas, x, y, width):
    if canvas:
        canvas.setStrokeColor(RULE)
        canvas.setLineWidth(0.7)
        canvas.line(x, y, x + width, y)


def draw_table(canvas, rows, top, scale):
    size, pad = 18 * scale, 11 * scale
    if not rows or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("Expected a header and equally sized rows")
    widths = []
    for column in zip(*rows):
        lengths = [pdfmetrics.stringWidth(cell, "Vera", size) for cell in column]
        widths.append(max(3 * size, *lengths) ** 0.65)
    widths = [COLUMN * width / sum(widths) for width in widths]
    for i, row in enumerate(rows):
        cells = [paragraph(value, width - 2 * pad, size, "VeraBold" if i == 0 else "Vera",
                           BLUE if i == 0 else INK, spacing=1.25)
                 for value, width in zip(row, widths)]
        height = max(cell.height for cell in cells) + 1.5 * pad
        if i == 0 and canvas:
            canvas.setFillColor(PALE)
            canvas.rect(MARGIN, top - height, COLUMN, height, fill=1, stroke=0)
        left = MARGIN
        for cell, width in zip(cells, widths):
            draw_text(canvas, cell, left + pad, top - 0.75 * pad)
            left += width
        top -= height
        rule(canvas, MARGIN, top, COLUMN)
    return top


def draw_code(canvas, lines, top, scale):
    size, pad = 20 * scale, 13 * scale
    line_height = size * 1.34
    bottom = top - 2 * pad - len(lines) * line_height
    for line in lines:
        if not line.isascii() or "\t" in line:
            raise ValueError(f"Use printable ASCII and spaces in code: {line!r}")
        if pdfmetrics.stringWidth(line, "Courier", size) > COLUMN - 2 * pad:
            raise DoesNotFit(f"Code too wide: {line!r}")
    if canvas:
        canvas.setFillColor(PALE)
        canvas.rect(MARGIN, bottom, COLUMN, top - bottom, fill=1, stroke=0)
        canvas.setFont("Courier", size)
        canvas.setFillColor(INK)
        for i, line in enumerate(lines):
            canvas.drawString(MARGIN + pad, top - pad - size - i * line_height, line)
    return bottom


def draw_slide(canvas, slide, scale):
    heading = paragraph(slide["title"], COLUMN, 36 * scale, "VeraBold", spacing=1.12)
    y = draw_text(canvas, heading, MARGIN, 453) - 22 * scale
    body = paragraph(slide["body"], COLUMN, 22 * scale)
    y = draw_text(canvas, body, MARGIN, y) - 19 * scale
    if "code" in slide and "table" in slide:
        raise ValueError("Choose one exhibit per page")
    if "code" in slide:
        y = draw_code(canvas, slide["code"], y, scale)
    if "table" in slide:
        y = draw_table(canvas, slide["table"], y, scale)
    note = paragraph(slide["takeaway"], COLUMN - 20, 19 * scale, color=BLUE)
    if y < 32 + note.height + 14:
        raise DoesNotFit(f"Exhibit collides with the footer: {slide['title']}")
    if canvas:
        canvas.setFillColor(BLUE)
        canvas.rect(MARGIN, 32, 3, note.height, fill=1, stroke=0)
        note.drawOn(canvas, MARGIN + 17, 32)


def fit_slide(canvas, slide):
    for scale in (1, 0.96, 0.92, 0.88, 0.84):
        try:
            draw_slide(None, slide, scale)
        except DoesNotFit:
            if scale == 0.84:
                raise
        else:
            draw_slide(canvas, slide, scale)
            return


def page_header(canvas, page, total, label, starter_url):
    if label:
        canvas.setFillColor(BLUE)
        canvas.setFont("VeraBold", 11)
        canvas.drawString(MARGIN, 495.5, label)
        right = MARGIN + pdfmetrics.stringWidth(label, "VeraBold", 11)
        canvas.linkURL(starter_url, (MARGIN, 492, right, 508), thickness=0)
    canvas.setFillColor(MUTED)
    canvas.setFont("Vera", 11)
    canvas.drawRightString(WIDTH - MARGIN, 495.5, f"{page} / {total}")
    rule(canvas, MARGIN, 482, COLUMN)


def divider_heading(title):
    # Balance two lines when the title exceeds the full column.
    def width(text):
        return pdfmetrics.stringWidth(text, "VeraBold", 44)

    if width(title) > COLUMN and "\n" not in title:
        words = title.split()
        breaks = [(" ".join(words[:i]), " ".join(words[i:])) for i in range(1, len(words))]
        if breaks:
            first, second = min(breaks, key=lambda lines: max(map(width, lines)))
            if max(width(first), width(second)) <= COLUMN:
                title = first + "\n" + second
    return paragraph(title, COLUMN, 44, "VeraBold", spacing=1.12)


def draw_divider(canvas, label, title, subtitle, starter_url=None):
    kicker = paragraph(label, COLUMN, 15, "VeraBold", BLUE)
    bottom = draw_text(canvas, kicker, MARGIN, 330)
    if starter_url:
        right = MARGIN + pdfmetrics.stringWidth(label, "VeraBold", 15)
        canvas.linkURL(starter_url, (MARGIN, bottom, right, 330), thickness=0)
    heading = divider_heading(title)
    bottom = draw_text(canvas, heading, MARGIN, 296)
    if subtitle:
        prompt = paragraph(subtitle, COLUMN, 20, color=MUTED)
        bottom = draw_text(canvas, prompt, MARGIN, bottom - 22)
    if bottom < 32:
        raise DoesNotFit(f"Title and subtitle exceed the page: {title}")


def build(source):
    deck = json.loads(source.read_text(encoding="utf-8"))
    cover = {"section": deck["title"], "subtitle": deck.get("subtitle")}
    pages = [cover, *deck["slides"]]
    if source.stem == "extra_environment":
        label = "Optional lab"
        starter = "extras/virtual-environments.md"
    else:
        label = f"Practice {source.stem[2:4]}"
        starter = f"exercises/{source.stem}.py"
    breadcrumb = f"{label} / {deck['title']}"
    starter_url = f"https://github.com/allenlinsh/python-handbook/blob/main/{starter}"
    canvas = Canvas(str(HERE / source.with_suffix(".pdf").name), pagesize=(WIDTH, HEIGHT),
                    invariant=True, pageCompression=True)
    canvas.setTitle(breadcrumb)
    canvas.setAuthor("Python handbook")
    section_number = 0
    for page, slide in enumerate(pages, 1):
        if "section" in slide:
            section_number += 1
            canvas.setFillColor(PALE)
            canvas.rect(0, 0, WIDTH, HEIGHT, fill=1, stroke=0)
        page_header(canvas, page, len(pages), breadcrumb if page > 1 else None, starter_url)
        if "section" in slide:
            section_label = label if page == 1 else f"Section {section_number}"
            draw_divider(canvas, section_label, slide["section"], slide.get("subtitle"),
                         starter_url if page == 1 else None)
        else:
            fit_slide(canvas, slide)
        canvas.showPage()
    canvas.save()


if __name__ == "__main__":
    for source in sorted((HERE / "source").glob("ex*.json")):
        build(source)
