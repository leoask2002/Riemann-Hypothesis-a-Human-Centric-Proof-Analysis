"""Generate the six labelled diagrams from stated quantities and verified graph data."""
import csv
import math
from html import escape
from pathlib import Path
from reportlab.graphics import renderSVG
from reportlab.graphics.shapes import Drawing, Line, Rect, Circle, String, PolyLine
from reportlab.lib.colors import HexColor

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"
INK, GREEN, BLUE, RUST, GRID, PALE = map(HexColor, ["#193733","#00614e","#294e87","#97451f","#becdc5","#e4eee6"])
W, H = 500, 255


def label(d, x, y, text, size=14, anchor="start", color=INK, bold=False):
    d.add(String(x, y, text, fontName="Helvetica-Bold" if bold else "Helvetica",
                 fontSize=size, fillColor=color, textAnchor=anchor))


def line(d, x, y, xx, yy, color=INK, width=1.5, dash=None):
    d.add(Line(x, y, xx, yy, strokeColor=color, strokeWidth=width, strokeDashArray=dash))


def point(d, x, y, color=GREEN):
    d.add(Circle(x, y, 4, fillColor=color, strokeColor=color))


def save(d, name, title, desc):
    raw = renderSVG.drawToString(d)
    start = raw.index("<svg")
    raw = raw[start:]
    index = raw.index(">")+1
    raw = raw[:index-1]+' role="img" aria-labelledby="title-'+name+' desc-'+name+'">' + (
        '<title id="title-'+name+'">'+escape(title)+'</title><desc id="desc-'+name+'">'+escape(desc)+'</desc>') + raw[index:]
    (FIG / (name+".svg")).write_text(raw, encoding="utf-8", newline="\n")


def frame():
    d = Drawing(W, H)
    d.add(Rect(0, 0, W, H, fillColor=HexColor("#fffefa"), strokeColor=None))
    return d


def exponent_room():
    d = frame()
    label(d, 28, 220, "Real parts and bound exponents", 19, bold=True)
    start, stop = 49, 449
    y = 124
    line(d, start-12, y, stop+16, y)
    for value, text, who, color, above in [
        (.5,"0.500","critical line",INK,False),(.509,"0.509","geometric bound",GREEN,True),
        (.52,"0.520","window threshold",BLUE,False),(.54,"0.540","proposed zero",RUST,True)]:
        x = start+(stop-start)*(value-.5)/.04
        line(d, x, y, x, y+(28 if above else -24), color)
        point(d,x,y,color)
        label(d,x,y+(36 if above else -43),text,15,"middle",color,True)
        label(d,x,y+(56 if above else -65),who,12,"middle",color)
    label(d,28,24,"Example with epsilon = 0.001 and theta = 0.520.",13)
    save(d,"exponent-room","Room between exponents","0.500 < 0.509 < 0.520 < 0.540. The bound lies below the analytic threshold.")


def moment():
    d=frame()
    label(d,24,225,"A derivative weight on a good window",19,bold=True)
    lo,hi=.85,1.67
    x=lambda u: 50+415*(u-lo)/(hi-lo)
    y=lambda v: 55+129*v
    d.add(Rect(x(1),y(0),x(1.5)-x(1),y(1)-y(0),strokeColor=None,fillColor=PALE))
    for v in (0,.5,1):
        line(d,x(lo),y(v),x(hi),y(v),GRID,1)
        label(d,45,y(v)-4,f"{v:g}",11,"end")
    for u in (1,1.25,1.5):
        line(d,x(u),y(0)-3,x(u),y(1),GRID,1,[3,3])
        label(d,x(u),y(0)-17,f"{u:g}",13,"middle")
    points=[]
    for i in range(331):
        u=lo+(hi-lo)*i/330
        v=math.exp(420*math.log(u/1.25)-336*(u-1.25))
        points.extend([x(u),y(v)])
    d.add(PolyLine(points,strokeColor=GREEN,strokeWidth=3,fillColor=None))
    label(d,x(1.25),y(1)+6,"peak at 1.25",13,"middle",GREEN,True)
    label(d,24,14,"u = log x. Shading marks [1, 1.5]. Peak scaled to 1.",13)
    save(d,"moment-window","A normalized derivative kernel inside its window","Shape u^420 exp(-336u), divided by its peak value at 1.25. The shaded interval extends from 1 to 1.5. This is an illustrative shape, not a proof of the tail estimate.")


def scale():
    d=frame()
    label(d,22,227,"The host interval fits the arithmetic one",19,bold=True)
    x=lambda v: 47+(v-390)*420/430
    for value in (400,500,600,700,800):
        line(d,x(value),54,x(value),176,GRID,1,[3,3])
        label(d,x(value),34,str(value),12,"middle")
    for bottom,right,title,color in [(157,800,"Cohomology covers z from W to W squared",BLUE),
                                     (88,600.5,"Host points, converted to z = x / k",GREEN)]:
        label(d,30,bottom+20,title,14,color=color,bold=True)
        line(d,x(400),bottom,x(right),bottom,color,7)
        point(d,x(400),bottom,color);point(d,x(right),bottom,color)
        label(d,x(right),bottom-20,str(right),12,"end",color)
    label(d,25,11,"Horizontal axis: log base k of z. Here W = k^400, k > 1.",13)
    save(d,"scale-transport","Rescaling a host interval","The available z-exponent interval is [400,800]. The rescaled requested interval is [400,600.5], entirely inside it. Both begin at 400.")


def balance():
    d=frame()
    label(d,23,225,"Why a chain near the square root?",19,bold=True)
    x=lambda a: 55+(a-.2)*410/.6
    y=lambda e: 55+(e-.2)*124/.6
    for a in (.2,.35,.5,.65,.8):
        line(d,x(a),53,x(a),184,GRID,1,[2,4])
        label(d,x(a),37,str(a),12,"middle")
    for e in (.2,.5,.8):
        label(d,49,y(e)-4,str(e),12,"end")
    line(d,x(.2),y(.2),x(.8),y(.8),GREEN,3)
    line(d,x(.2),y(.8),x(.8),y(.2),RUST,2.5,[6,3])
    point(d,x(.5),y(.5),INK)
    label(d,62,190,"1 - a  (cost x/m)",13,color=RUST,bold=True)
    label(d,458,190,"a  (cost m)",13,"end",GREEN,True)
    label(d,24,14,"Horizontal: chain exponent a. Vertical: leading cost exponent.",13)
    save(d,"chain-balance","Competing powers of the chain length","For m=x^a the leading exponents a and 1-a cross at one half. Their larger value is minimized there. The theorem separately pays positive epsilon losses.")


def mirror():
    d=frame()
    label(d,22,224,"Where the reflected zero would be",19,bold=True)
    x=lambda s: 61+385*s
    y=lambda t: 119+30*t
    d.add(Rect(x(.5),52,x(1)-x(.5),137,fillColor=PALE,strokeColor=None))
    line(d,x(0),y(0),x(1)+9,y(0),INK,1)
    for s in (0,.5,1):
        line(d,x(s),52,x(s),191,BLUE if s==.5 else GRID,1.5,[4,3])
        label(d,x(s),35,str(s),12,"middle")
    line(d,x(.25),y(2),x(.75),y(-2),RUST,1.7,[3,4])
    point(d,x(.25),y(2),BLUE);point(d,x(.75),y(-2),RUST)
    label(d,x(.25)-6,y(2)+10,"s = 0.25 + 2i",14,"middle",BLUE,True)
    label(d,x(.75)+9,y(-2)+9,"1 - s = 0.75 - 2i",14,"start",RUST,True)
    label(d,25,10,"Horizontal: real part. Vertical: imaginary part. Shaded: right half.",13)
    save(d,"reflected-zero","A zero reflected with the inverse character","A hypothetical zero at 0.25+2i descends to the conductor and reflects to 0.75-2i of the inverse primitive character. The shaded part of the open strip has real part greater than one half.")


def reuse():
    d=frame()
    label(d,22,226,"Reuse and mathematical leverage",19,bold=True)
    with (ROOT/"checks/landmark-sample.csv").open(encoding="utf-8",newline="") as f:
        rows=list(csv.DictReader(f))
    for i,row in enumerate(rows):
        y=180-i*38
        label(d,22,y-3,row["label"],13)
        value=int(row["direct"])
        length=34*math.log10(value)
        line(d,220,y,220+length,y,GREEN,4)
        point(d,220+length,y)
        label(d,232+length,y-4,f"{value:,}",13,color=INK,bold=True)
    label(d,22,12,"Direct users in the release. Horizontal length uses log base 10.",13)
    save(d,"landmark-reuse","Direct users of four declarations","D7 has 138867 direct users, isLocalField 3813, everyCharacter 2 and the prime-window criterion 1. Each belongs to all five target cones.")


if __name__ == "__main__":
    FIG.mkdir(parents=True,exist_ok=True)
    for make in (exponent_room,moment,scale,balance,mirror,reuse):
        make()
