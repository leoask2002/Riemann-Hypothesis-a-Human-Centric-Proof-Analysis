"""Draw two exact finite models used to explain the sign and averaging arguments."""
from html import escape
from pathlib import Path

from reportlab.graphics import renderSVG
from reportlab.graphics.shapes import Circle, Drawing, Line, Rect, String
from reportlab.lib.colors import HexColor

FIG = Path(__file__).with_name("figures")
INK, GREEN, COPPER, GRAY, LIGHT = map(HexColor, ("#1b3337", "#16675c", "#aa5637", "#63737c", "#d2ddda"))


def label(drawing, x, y, text, *, color=INK, size=11, anchor="start", bold=False):
    drawing.add(String(x, y, text, textAnchor=anchor, fillColor=color, fontSize=size,
                       fontName="Helvetica-Bold" if bold else "Helvetica"))


def line(drawing, x1, y1, x2, y2, color, weight=1):
    drawing.add(Line(x1, y1, x2, y2, strokeColor=color, strokeWidth=weight))


def save(drawing, key, title, description):
    raw = renderSVG.drawToString(drawing)
    raw = raw[raw.index("<svg"):]
    end = raw.index(">")
    raw = (raw[:end] + f' role="img" aria-labelledby="{key}-title {key}-desc">' +
           f'<title id="{key}-title">{escape(title)}</title><desc id="{key}-desc">{escape(description)}</desc>' +
           raw[end + 1:])
    (FIG / (key + ".svg")).write_text(raw, encoding="utf-8")


def signed_atoms():
    d = Drawing(550, 244)
    xp, yp = lambda m: 55 + 57*m, lambda v: 104 + 14*v
    for v in (-4, -2, 0, 2, 4, 6):
        y = yp(v)
        line(d, 54, y, 403, y, GRAY if v == 0 else LIGHT)
        label(d, 45, y-3, str(v), anchor="end", size=10)
    for m in range(7):
        x = xp(m)
        line(d, x, 29, x, 33, GRAY)
        label(d, x, 15, str(m), anchor="middle", size=10)
    line(d, 55, 32, 398, 32, GRAY)
    label(d, 54, 225, "Moment value", bold=True)
    label(d, 410, 15, "negative mass M", size=10)
    for fn, color, text in [(lambda m: 1+m, INK, "off-axis norm"),
                            (lambda m: 1-m, COPPER, "real moment"),
                            (lambda m: 2, GREEN, "sum of the two")]:
        line(d, xp(0), yp(fn(0)), xp(6), yp(fn(6)), color, 2.3)
        d.add(Circle(xp(6), yp(fn(6)), 2.7, fillColor=color, strokeWidth=0))
        label(d, 410, yp(fn(6))-3, text, color=color, bold=True)
    save(d, "signed-two-atom", "A two-atom signed moment", "As M runs from zero to six, the off-axis norm increases from one to seven, the real moment falls from one to minus five, and their sum stays at two.")


def projection():
    d = Drawing(554, 198)
    x0, step = 135, 50
    for j in range(8):
        x = x0 + j*step
        label(d, x, 162, str(j), anchor="middle", bold=True)
        for y, keep in ((131, j%2==0), (93, j in (0,4)), (55, j in (2,6))):
            d.add(Rect(x-15, y-9, 30, 20, fillColor=GREEN if keep else HexColor("#f1f4f3"), strokeColor=LIGHT))
            label(d, x, y-4, "1" if keep else "0", color=HexColor("#ffffff") if keep else GRAY, anchor="middle", bold=keep)
    for y, text in ((162,"character index j"),(128,"after averaging"),(90,"retained target"),(52,"extra survivors")):
        label(d, 8, y, text, size=10, bold=y==162)
    label(d, 8, 16, "Cyclic group of order 8; average over the subgroup {0, 4}.", size=10)
    save(d, "fourier-survivors", "The subgroup projection in eight coordinates", "Indices zero, two, four and six survive. Retaining zero and four leaves two and six requiring a separate estimate.")


if __name__ == "__main__":
    FIG.mkdir(exist_ok=True)
    signed_atoms()
    projection()
