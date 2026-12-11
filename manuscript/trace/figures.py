"""Draw the vector figures from the exact register used for this edition."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
import json,math
D=Path(__file__).resolve().parent
R=json.loads((D/'../v2/methods/register.json').read_text(encoding='utf8'))
ink='#17364c';green='#036770'; rust='#ae481e';grey='#516777'; pale='#dce8e8'
def page(name,w,h):
    global c
    c=Canvas(str(D/(name+'.pdf')),pagesize=(w,h),invariant=1); c.setTitle(name)
def txt(x,y,s,size=9,col=ink,font='Helvetica',center=False):
    c.setFont(font,size);c.setFillColor(HexColor(col));(c.drawCentredString if center else c.drawString)(x,y,s)
def line(a,b,x,y,col=ink,w=1):
    c.setLineWidth(w);c.setStrokeColor(HexColor(col));c.line(a,b,x,y)
def arrow(a,b,x,y,col=ink):
    line(a,b,x,y,col,1.1)
    p=math.atan2(y-b,x-a)
    for offset in [-.51,.51]:line(x,y,x-5*math.cos(p+offset),y-5*math.sin(p+offset),col,1.1)
def mark(x,y,kind,s=3):
    c.setStrokeColor(HexColor(ink));c.setLineWidth(.85)
    if kind in ['2+','derived']:
        c.setFillColor(HexColor(green));c.circle(x,y,s,fill=1,stroke=0)
    elif kind in ['open','0']:
        c.setStrokeColor(HexColor(rust));c.setLineWidth(1.25);c.circle(x,y,s-.35,fill=0,stroke=1)
    elif kind=='1':
        c.setFillColor(HexColor(ink));c.rect(x-s+.4,y-s+.4,2*s-.8,2*s-.8,fill=1,stroke=0)
    else:
        line(x-s,y-s,x+s,y+s,ink,1.2);line(x-s,y+s,x+s,y-s,ink,1.2)
def route():
    page('route',448,129)
    for a,b,u in [(0,147,'01   COMPATIBLE DATA'),(166,316,'02   FIXED OBSERVABLE'),(334,448,'03   CONSEQUENCE')]:
        txt(a,115,u,8.2,grey,'Helvetica-Bold');line(a,108,b,108,pale,1)
    for y,s,t,u in [(89,'Arithmetic','G08   G13   G14','J09   J12   J14'),(37,'Geometry','G31','J18   J20')]:
        txt(0,y,s,10,ink,'Helvetica-Bold');txt(0,y-12,t,8.5);txt(0,y-23,u,8.5,grey)
        arrow(78,y-8,107,58,rust)
    txt(112,68,'OPEN',8,rust,'Helvetica-Bold');txt(112,44,'G17 / J16',8,rust,'Helvetica-Bold')
    arrow(111,58,160,58,green)
    txt(167,75,'One prime sum',11,green,'Helvetica-Bold');txt(167,61,'upper bound (2)',10,ink);txt(167,47,'across the interval',9)
    arrow(268,58,326,58,green)
    txt(334,75,'Zero-free region',10,ink,'Helvetica-Bold');txt(334,59,'Re s >',10,ink);c.setLineWidth(.93);c.setStrokeColor(HexColor(ink));c.ellipse(368,59,373,67,stroke=1,fill=0);line(368,63,373,63,ink,.9)
    txt(334,35,'Reflect and descend',9);txt(334,22,'to five conclusions',9)
    txt(167,22,'The character stays fixed.',8.8,grey,'Helvetica-Oblique')
    c.showPage();c.save()
def census():
    grades=json.loads((D/'passages.json').read_text(encoding='utf8'))
    page('census',448,102)
    for x,s in [(0,'BEST HISTORICAL MATCH'),(146,'OPERATIONS'),(346,'DERIVED'),(412,'OPEN')]:txt(x,88,s,8,grey,'Helvetica-Bold')
    line(0,81,448,81,pale)
    for j,(k,label) in enumerate([('W','Whole operation'),('C','Constituent only'),('T','Trade-off only')]):
        rows=[r for r in R if min([v['grade'] for v in grades if v['id']==r['id']],key='WCTU'.index)==k]
        n=len(rows);m=sum(r['status']=='derived' for r in rows)
        y=65-24*j
        txt(0,y-3,label,10,ink);line(146,y,146+6.1*m,y,green,8);line(146+6.1*m,y,146+6.1*n,y,rust,8)
        txt(366,y-3,str(m)+' of '+str(n),9.5,green,'Helvetica-Bold',True);txt(424,y-3,str(n-m),9.5,rust,'Helvetica-Bold',True)
    c.showPage();c.save()
def exponent():
    page('exponent',430,122)
    line(24,22,408,22,grey,.7);line(24,22,24,108,grey,.7)
    line(24,103,312,22,green,1.8);line(312,22,408,22,green,1.8);mark(312,22,'derived',4)
    for x,l in [(24,'0'),(216,'1/2'),(312,'B = 3/4'),(408,'1')]:txt(x,8,l,8.4,ink,center=True)
    txt(0,100,'9/8',8,ink);txt(47,103,'Mass exponent',8,grey,'Helvetica-Bold')
    txt(145,94,'Below B',9,green,'Helvetica-Bold');txt(145,82,'Positive power growth',8.6)
    line(312,31,312,52,rust,.9);txt(260,88,'At an attained boundary',9,rust,'Helvetica-Bold')
    txt(260,75,'Exponent zero, but at least',8.8);txt(260,63,'logarithmic mass',8.8)
    txt(346,34,'Above B',8.5,green,'Helvetica-Bold')
    c.showPage();c.save()

def threshold():
    page('threshold',432,125)
    X=lambda m:48+(m-1)*69
    Y=lambda t:22+84*math.log(t/100)/math.log(8)
    for t in [100,200,400,800]:
        y=Y(t);line(33,y,411,y,pale,.7);txt(5,y-3,str(t),8,grey)
    y=Y(154);line(33,y,411,y,rust,1.1);txt(336,y+4,'Agreement 154',8,rust,'Helvetica-Bold')
    for m in range(1,7):
        v=3**15*2310**(m*(m+1)//2)
        h=(6*v**.2)**(1/m)
        x=X(m);y=Y(h)
        line(x,Y(100),x,y,grey,.8) if h>154 else None
        mark(x,y,'derived' if h<154 else '0',3.5)
        txt(x,y+6 if h>154 else 13,f'{h:.2f}',8.1,ink,'Helvetica-Bold',True)
        txt(x,4,f'm = {m}',8.5,ink,center=True)
    txt(203,113,'Required product (log scale)',8.5,grey,center=True)
    c.showPage();c.save()

def visits():
    page('visits',408,76)
    line(43,39,358,39,grey)
    for i in range(4):
        x=43+105*i
        if i!=2:mark(x,39,'derived',5.5)
        else:
            c.setFillColor(HexColor('#ffffff'));c.setStrokeColor(HexColor(grey));c.circle(x,39,5,fill=1,stroke=1)
        txt(x,20,str(i),10,ink,'Helvetica-Bold',True)
        txt(x,7,'visit' if i!=2 else 'outside set',8,grey,center=True)
    for x,z,t in [(43,148,'gap 1'),(148,358,'gap 2')]:
        line(x,52,x,58,rust);line(x,58,z,58,rust);line(z,58,z,52,rust)
        txt((x+z)/2,63,t,9,rust,'Helvetica-Bold',True)
    c.showPage();c.save()

if __name__=='__main__':route();census();threshold();visits();exponent()
