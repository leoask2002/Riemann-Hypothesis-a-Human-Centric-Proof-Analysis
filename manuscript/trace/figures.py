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
    txt(167,75,'One prime sum',11,green,'Helvetica-Bold');txt(167,61,'uniform upper bound',10,ink);txt(167,47,'across the interval',9)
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

def families():
    from collections import Counter
    items=json.loads((D/'../v2/ideas/catalogue.json').read_text(encoding='utf8'))
    page('families',444,172)
    txt(0,160,'PROJECT FAMILY',8,grey,'Helvetica-Bold')
    for x,s,col in [(169,'Comparable use',green),(270,'Components',rust)]:
        line(x,163,x+12,163,col,5);txt(x+17,160,s,8,grey,'Helvetica-Bold')
    txt(428,160,'N',8,grey,'Helvetica-Bold',True)
    for i,(k,title) in enumerate(zip('AGCMDVHLS',['Analysis and reflection','Arithmetic and geometry','Cluster examples','Alternative approaches','Proof analytics','Visual explanations','Reading strategies','Learning studies','Research strategy'])):
        y=142-16.5*i
        a=[v for v in items if v['id'][0]==k]
        z=sum(v['verdict']=='Pre-existent' for v in a)
        txt(0,y-3,k,8,grey,'Helvetica-Bold');txt(17,y-3,title,9)
        line(169,y,169+4.25*z,y,green,7);line(169+4.25*z,y,169+4.25*len(a),y,rust,7)
        txt(428,y-3,str(len(a)),9,ink,'Helvetica-Bold',True)
    c.showPage();c.save()
if __name__=='__main__':families()

def history():
    page('history',448,104)
    line(20,55,427,55,pale,2.6)
    for i,(year,author,task) in enumerate([('1946','Behrend','midpoints'),('1969','Stepanov','multiplicity'),('1986','Kaczorowski / Pintz','late intervals'),('2003','Alon / Shapira','weighted means'),('2022','Fraser','small losses'),('2026','Alpöge / Claude','new proof')]):
        x=[24,100,184,268,338,408][i]
        above=i%2==0
        col=rust if i==5 else green
        line(x,55,x,72 if above else 39,col,.85)
        mark(x,55,'2+' if i!=5 else 'open',3.4)
        txt(x,91 if above else 24,year,8.8,col,'Helvetica-Bold',True)
        txt(x,80 if above else 13,author,8.5,ink,'Helvetica-Bold',True)
        txt(x,64 if not above else 38,task,8.4,grey,'Helvetica',True)
    c.showPage();c.save()
if __name__=='__main__':history()

def coverage():
    a=json.loads((D/'controls.json').read_text())['groups']
    page('coverage',448,115)
    rows=[x for g in ('ai','human') for x in a[g]]
    for j,(s,t,n) in enumerate([('Proofs with any match',sum(r[2]+r[3]>0 for r in rows),len(rows)),('Matched operations',sum(r[2]+r[3] for r in rows),sum(sum(r[2:5]) for r in rows)),('Fully matched proofs',sum(r[4]==0 for r in rows),len(rows))]):
        y=82-j*31
        txt(0,y-3,s,9.4,ink,'Helvetica-Bold')
        line(126,y,349,y,pale,9);line(126,y,126+223*t/n,y,green if j!=2 else rust,9)
        txt(361,y-3,f'{t:,} / {n:,}',9.3,ink,'Helvetica-Bold')
    txt(126,102,'INITIAL SEARCH',8,grey,'Helvetica-Bold')
    txt(349,102,'100%',8,grey,'Helvetica',True)
    c.showPage();c.save()
if __name__=='__main__':coverage()

def exchange():
    page('exchange',448,109)
    for i,(x,name,l1,l2) in enumerate([(0,'Invent','State a useful lemma.','Find its sharp limit.'),(119,'Expose','Supply one lemma','or a neutral text.'),(237,'Test','Check the answer','and its method.'),(351,'Learn','Name the missing','hypothesis.')]):
        txt(x,94,'0'+str(i+1)+'   '+name.upper(),8.1,green if i!=3 else rust,'Helvetica-Bold')
        txt(x,75,l1,8.7);txt(x,63,l2,8.7)
        if i<3:arrow(x+79,96,x+107,96,grey)
    line(419,52,419,37,green,1);line(419,37,20,37,green,1);arrow(20,37,20,52,green)
    txt(220,15,'A failed transfer can become a new theorem to prove.',9,green,'Helvetica-Oblique',True)
    c.showPage();c.save()
if __name__=='__main__':exchange()

def transfer():
    page('transfer',448,120)
    for x,t in [(0,'A TRIANGLE OF SLOPES'),(266,'THREE VISITS IN AN ORBIT')]:
        txt(x,107,t,8.3,grey,'Helvetica-Bold')
    for x,y,w,h in [(14,40,78,88),(78,88,165,40),(14,40,165,40)]:line(x,y,w,h,green,1.25)
    for x,y,t in [(14,40,'i'),(78,88,'j'),(165,40,'k')]:
        mark(x,y,'2+',3.1);txt(x-9,y+4,t,10,ink,'Times-Italic')
    for x,y,t in [(39,72,'u'),(128,72,'v'),(88,28,'w')]:txt(x,y,t,11,ink,'Times-Italic',True)
    arrow(187,61,249,61,rust)
    txt(218,72,'same relation',8.5,rust,'Helvetica-Bold',True)
    line(268,57,443,57,pale,2)
    for x,t in [(275,'x'),(326,'y'),(436,'z')]:
        mark(x,57,'2+',3.5);txt(x,40,t,11,ink,'Times-Italic',True)
    for x,z,t in [(275,326,'a'),(326,436,'b')]:
        line(x,69,x,75,green);line(x,75,z,75,green);line(z,75,z,69,green);txt((x+z)/2,81,t,10.5,ink,'Times-Italic',True)
    txt(87,6,'(j - i) u + (k - j) v = (k - i) w',11.3,ink,'Times-Italic',True)
    txt(355,6,'b x + a z = (a + b) y',11.3,ink,'Times-Italic',True)
    c.showPage();c.save()
if __name__=='__main__':transfer()
