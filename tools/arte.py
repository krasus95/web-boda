"""Genera las ilustraciones de la web (img/*.svg y la textura de papel)."""
import math, random, os
from PIL import Image
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img')
R,D,B,V,VO,OC,M,P,T='#a81f3f','#6d1029','#e9b7ae','#76823a','#3f4822','#d99a2c','#8d6079','#f5f3ee','#33121f'
f=lambda n:f'{n:.1f}'
def leaf(x,y,l,a,c,w=.2,vein=VO):
    w*=l
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(a)})"><path fill="{c}" d="M0 0C{f(l*.25)} {f(-w)} {f(l*.7)} {f(-w)} {f(l)} 0C{f(l*.7)} {f(w*.9)} {f(l*.3)} {f(w)} 0 0"/>'
     f'<path fill="{vein}" opacity=".28" d="M0 0Q{f(l*.5)} {f(w*.2)} {f(l)} 0C{f(l*.7)} {f(w*.9)} {f(l*.3)} {f(w)} 0 0"/>'
     f'<path fill="none" stroke="{vein}" stroke-width="{f(max(1,l*.018))}" stroke-linecap="round" d="M{f(l*.04)} 1Q{f(l*.5)} {f(-w*.12)} {f(l*.9)} -1"/></g>')
def crown(r,c,s):
    p=f'M{f(-r*.24)} {f(r*.86)}L{f(-r*.42)} {f(r*1.4)}L{f(-r*.16)} {f(r*1.2)}L{f(-r*.02)} {f(r*1.5)}L{f(r*.14)} {f(r*1.2)}L{f(r*.42)} {f(r*1.38)}L{f(r*.24)} {f(r*.86)}Z'
    return f'<path fill="{c}" stroke="{s}" stroke-width="{f(r*.035)}" stroke-linejoin="round" d="{p}"/>'
def body(r): return f'M0 {f(-r)}C{f(r*.62)} {f(-r*1.04)} {f(r*1.08)} {f(-r*.5)} {f(r*1.02)} {f(r*.1)}C{f(r*.96)} {f(r*.66)} {f(r*.5)} {f(r*.98)} 0 {f(r*.96)}C{f(-r*.52)} {f(r*.98)} {f(-r)} {f(r*.64)} {f(-r*1.03)} {f(r*.06)}C{f(-r*1.06)} {f(-r*.5)} {f(-r*.6)} {f(-r*1.02)} 0 {f(-r)}Z'
def pome(x,y,r,a=0,opened=False,seed=1):
    g=random.Random(seed); s=f'<g transform="translate({f(x)} {f(y)}) rotate({f(a)})">'+crown(r,'#8c1733',D)
    s+=f'<path fill="{R}" d="{body(r)}"/><path fill="{D}" opacity=".5" d="M{f(r*.62)} {f(-r*.8)}C{f(r*1.12)} {f(-r*.4)} {f(r*1.12)} {f(r*.3)} {f(r*.8)} {f(r*.62)}C{f(r*.5)} {f(r*.98)} {f(-r*.2)} {f(r*1.03)} {f(-r*.5)} {f(r*.84)}C{f(r*.3)} {f(r*.8)} {f(r*.84)} {f(r*.1)} {f(r*.62)} {f(-r*.8)}Z"/>'
    if opened:
        s+=f'<path fill="#f3d9c4" stroke="{D}" stroke-width="{f(r*.03)}" d="M{f(-r*.1)} {f(-r*.72)}C{f(r*.5)} {f(-r*.66)} {f(r*.72)} {f(-r*.1)} {f(r*.52)} {f(r*.4)}C{f(r*.3)} {f(r*.74)} {f(-r*.36)} {f(r*.72)} {f(-r*.6)} {f(r*.3)}C{f(-r*.84)} {f(-r*.2)} {f(-r*.6)} {f(-r*.7)} {f(-r*.1)} {f(-r*.72)}Z"/>'
        pts=[]
        for _ in range(900):
            t=g.uniform(0,6.283);q=math.sqrt(g.random())*r*.53;px,py=q*math.cos(t)-r*.05,q*math.sin(t)*1.02
            if abs(px+r*.05-py*.25)<r*.035 or abs(py-r*.1+px*.3)<r*.035: continue
            if all((px-u)**2+(py-v)**2>(r*.135)**2 for u,v in pts): pts.append((px,py))
        for u,v in pts:
            an=math.degrees(math.atan2(v,u)); s+=f'<g transform="translate({f(u)} {f(v)}) rotate({f(an)})"><ellipse rx="{f(r*.078)}" ry="{f(r*.056)}" fill="{g.choice([R,"#c42f50","#8c1733"])}"/><circle cx="{f(-r*.02)}" cy="{f(-r*.018)}" r="{f(r*.014)}" fill="#fbe3dc"/></g>'
    else:
        s+=f'<path fill="none" stroke="#e98a8f" stroke-width="{f(r*.07)}" stroke-linecap="round" d="M{f(-r*.72)} {f(-r*.1)}Q{f(-r*.68)} {f(-r*.56)} {f(-r*.3)} {f(-r*.74)}"/>'
    return s+'</g>'
def flower(x,y,r,a):
    s=f'<g transform="translate({f(x)} {f(y)}) rotate({f(a)})">'
    for k in (-62,62,-32,32,0): s+=f'<g transform="rotate({k})"><path fill="{["#d9502f","#e36a3c"][k%64==0]}" d="M0 0C{f(r*.5)} {f(-r*.3)} {f(r*.55)} {f(-r*1.05)} 0 {f(-r*1.1)}C{f(-r*.55)} {f(-r*1.05)} {f(-r*.5)} {f(-r*.3)} 0 0"/></g>'
    return s+f'<path fill="#8c1733" d="M{f(-r*.3)} {f(-r*.2)}Q0 {f(-r*.42)} {f(r*.3)} {f(-r*.2)}L{f(r*.12)} {f(r*.4)}H{f(-r*.12)}Z"/><g stroke="{OC}" stroke-width="{f(r*.05)}" stroke-linecap="round"><path d="M0 {f(-r*.35)}V{f(-r*.75)}M{f(-r*.1)} {f(-r*.35)}L{f(-r*.24)} {f(-r*.68)}M{f(r*.1)} {f(-r*.35)}L{f(r*.24)} {f(-r*.68)}"/></g></g>'
def bz(p,t):
    a,b,c,d=p;u=1-t
    q=[u**3*a[i]+3*u*u*t*b[i]+3*u*t*t*c[i]+t**3*d[i] for i in (0,1)]
    v=[3*u*u*(b[i]-a[i])+6*u*t*(c[i]-b[i])+3*t*t*(d[i]-c[i]) for i in (0,1)]
    return q[0],q[1],math.degrees(math.atan2(v[1],v[0]))
def branch(p,n,l,w=7,cols=(V,'#8b9648','#5b672c'),seed=3,lw=.2,start=.08):
    g=random.Random(seed);s=f'<path fill="none" stroke="#5a3b2a" stroke-width="{w}" stroke-linecap="round" d="M{p[0][0]} {p[0][1]}C{p[1][0]} {p[1][1]} {p[2][0]} {p[2][1]} {p[3][0]} {p[3][1]}"/>'
    for i in range(n):
        t=start+(1-start)*i/n;x,y,a=bz(p,t);sg=1 if i%2 else -1
        s+=leaf(x,y,l*(1.05-.35*t)*g.uniform(.85,1.12),a+sg*g.uniform(34,58),g.choice(cols),lw)
    x,y,a=bz(p,1);return s+leaf(x,y,l*.75,a,cols[0],lw)
def save(n,w,h,s,extra=''): open(f'{O}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" {extra}>{s}</svg>')

# Rama de granado
s=branch([(-10,60),(150,40),(330,90),(520,60)],13,118,8,seed=4)
s+=branch([(120,52),(170,140),(170,230),(120,340)],9,100,6,seed=8)
s+=branch([(300,72),(350,130),(400,190),(395,270)],7,92,5,seed=9)
s+=pome(118,372,74,8)+pome(268,212,88,-9,True,5)+pome(400,322,54,-6)+flower(500,120,46,150)
save('rama',590,500,s)
# Ramita de olivo
s=branch([(10,150),(130,60),(270,60),(410,110)],17,92,4,('#7d8a4a','#98a266','#5b672c'),5,.13,.04)
for x,y in((120,112),(212,98),(300,108)): s+=f'<ellipse cx="{x}" cy="{y}" rx="12" ry="16" fill="{VO}"/><path d="M{x-5} {y-7}q2-4 5-4" stroke="#b9c08a" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
save('olivo',490,210,s)
save('granada',260,330,pome(130,162,104,-6,True,11)+leaf(128,59,92,-28,V)+leaf(126,59,66,-150,'#8b9648'))

# Panorámica
g=random.Random(7)
def cy(x,y,h,c=VO,c2='#2f371a'): w=h*.13; return f'<path fill="{c}" d="M{f(x)} {f(y-h)}C{f(x+w*1.2)} {f(y-h*.6)} {f(x+w*1.3)} {f(y-h*.15)} {f(x+w*.5)} {f(y)}H{f(x-w*.5)}C{f(x-w*1.3)} {f(y-h*.15)} {f(x-w*1.1)} {f(y-h*.6)} {f(x)} {f(y-h)}"/><path fill="{c2}" opacity=".6" d="M{f(x)} {f(y-h)}C{f(x+w*1.2)} {f(y-h*.6)} {f(x+w*1.3)} {f(y-h*.15)} {f(x+w*.5)} {f(y)}H{f(x)}Q{f(x+w*.5)} {f(y-h*.4)} {f(x)} {f(y-h)}"/>'
def tower(x,y,w,h,c='#c9775a',arch=0,roof=False):
    s=f'<path fill="{c}" d="M{x} {y}V{y-h}H{x+w}V{y}Z"/><path fill="#8f4637" opacity=".55" d="M{x+w*.66:.1f} {y}V{y-h}H{x+w}V{y}Z"/>'
    if roof: s+=f'<path fill="#8c3b30" d="M{x-6} {y-h}L{x+w/2:.1f} {y-h-w*.34:.1f}L{x+w+6} {y-h}Z"/>'
    else:
        n=max(3,int(w//13));u=w/(2*n-1)
        for i in range(n): s+=f'<path fill="{"#a9583f" if i>=n*.66 else c}" d="M{x+2*i*u:.1f} {y-h+1}v-9h{u:.1f}v9Z"/>'
    for i in range(arch): 
        ax=x+w*(i+1)/(arch+1); s+=f'<path fill="{D}" opacity=".75" d="M{ax-5:.1f} {y-h+42}v-14a5 5.5 0 0 1 10 0v14Z"/>'
    return s
s='<defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#b79db0"/><stop offset="1" stop-color="#e3c6c4"/></linearGradient></defs>'
s+='<path fill="url(#a)" d="M0 300L90 236L190 262L330 168L420 196L560 96L640 138L720 74L830 150L900 118L1020 190L1130 142L1260 214L1380 178L1500 240L1600 206V520H0Z"/>'
s+='<path fill="#fffdfa" d="M720 74L830 150L806 158L780 140L762 166L738 138L716 160L694 132L664 150L640 138Z M560 96L640 138L618 152L596 136L578 160L552 136L530 146L508 134Z M330 168L374 182L352 200L334 188L310 204L292 192Z M900 118L972 162L940 168L916 150L896 164L868 134Z M1130 142L1196 178L1160 186L1134 170L1104 180L1086 163Z"/>'
s+='<path fill="#b08098" opacity=".55" d="M0 350C200 280 380 330 560 290S980 260 1180 300S1480 290 1600 270V520H0Z"/>'
s+='<path fill="#8b9648" d="M0 420C160 400 300 350 480 322C640 300 1010 300 1160 326C1330 356 1480 380 1600 372V560H0Z"/>'
for x,y,h in((452,334,60),(478,330,80),(1186,336,84),(1214,342,62),(1240,348,72)): s+=cy(x,y,h,'#5b672c')
s+=tower(520,322,44,60)+tower(556,326,96,36)+tower(640,324,58,112,arch=2)+tower(690,326,110,44)+tower(742,322,40,74,arch=1)
s+=tower(790,324,150,62,'#d58d6c',arch=6,roof=True)+tower(846,322,64,126,arch=3)+tower(930,326,120,38)+tower(1040,326,48,86,arch=2)+tower(1084,328,72,46)
s+='<path fill="none" stroke="#5a3b2a" stroke-width="2" d="M546 262v-40"/><path fill="#a81f3f" d="M546 222q14-6 26 1v13q-12-6-26-1Z"/>'
for i in range(46):
    x=500+i*15+g.uniform(-5,5);s+=f'<circle cx="{f(x)}" cy="{f(338+g.uniform(-6,14))}" r="{f(g.uniform(12,21))}" fill="{g.choice([V,"#5b672c","#8b9648"])}"/>'
# Albaicín
s+='<path fill="#5b672c" d="M0 440C180 420 340 420 520 404S960 400 1140 410S1440 420 1600 408V620H0Z"/>'
for row,(y0,n) in enumerate(((452,20),(494,17))):
    for i in range(n):
        w=g.uniform(56,92);x=i*1640/n-30+g.uniform(-12,12);h=g.uniform(40,66);y=y0+g.uniform(-6,10)
        s+=f'<path fill="{g.choice(["#fbf7f0","#f3e6da","#f7ede2"])}" d="M{f(x)} {f(y+60)}V{f(y-h*.3)}H{f(x+w)}V{f(y+60)}Z"/><path fill="#b98f8a" opacity=".45" d="M{f(x+w*.7)} {f(y+60)}V{f(y-h*.3)}H{f(x+w)}V{f(y+60)}Z"/><path fill="{g.choice(["#b95c43","#a84f3a","#c56f50"])}" d="M{f(x-5)} {f(y-h*.3)}L{f(x+w*.18)} {f(y-h*.3-17)}H{f(x+w*.82)}L{f(x+w+5)} {f(y-h*.3)}Z"/>'
        for k in range(2): s+=f'<path fill="{T}" opacity=".7" d="M{f(x+w*(.2+.28*k))} {f(y+8)}v-9a4.500 4.500 0 0 1 9 0v9Z"/>'
        if g.random()<.42: s+=cy(x+w+4,y+26,g.uniform(60,104))
# iglesia
s+='<path fill="#f7ede2" d="M286 520V372H340V520Z"/><path fill="#b98f8a" opacity=".5" d="M322 520V372H340V520Z"/><path fill="#b95c43" d="M280 372L313 338L346 372Z"/><path fill="none" stroke="#33121f" stroke-width="2.500" d="M313 338v-22m-7 8h14"/><path fill="#33121f" opacity=".75" d="M304 420v-22a9 9 0 0 1 18 0v22Z"/>'
s+=f'<path fill="{VO}" d="M0 552C200 530 420 556 640 544S1080 530 1280 548S1520 540 1600 534V640H0Z"/>'
save('panorama',1600,600,s,'preserveAspectRatio="xMidYMax slice"')

# Finca entre viñas
s=f'<rect width="900" height="640" fill="#f2c9a8"/><circle cx="700" cy="150" r="58" fill="#fbe9cf"/><path fill="#b98ba0" d="M0 300L120 220L250 262L400 170L520 226L640 190L780 250L900 210V460H0Z"/><path fill="#8b9648" d="M0 340C240 290 600 310 900 320V640H0Z"/>'
for x,h in((112,190),(150,150),(764,200),(806,156)): s+=cy(x,396,h)
s+='<path fill="#fffaf3" d="M210 410V262H690V410Z"/><path fill="#d9b3a6" opacity=".6" d="M210 410V392H690V410ZM612 392V262H690V392Z"/><path fill="#b95c43" d="M192 264L232 222H668L708 264Z"/><path fill="#fffaf3" d="M400 262V176H500V262Z"/><path fill="#d9b3a6" opacity=".6" d="M476 262V176H500V262Z"/><path fill="#a84f3a" d="M386 178L450 134L514 178Z"/>'
s+=f'<path fill="{T}" opacity=".8" d="M436 226v-20a14 14 0 0 1 28 0v20ZM424 410v-68a26 27 0 0 1 52 0v68Z"/>'
for x in(240,300,360,508,568,628): s+=f'<path fill="{VO}" d="M{x} 318v-28h30v28Z"/><path fill="{D}" opacity=".85" d="M{x} 398v-40a15 15 0 0 1 30 0v40Z"/>'
for i in range(5):
    y=440+i*44;k=.7+i*.2
    s+=f'<path fill="{["#76823a","#6a7633"][i%2]}" d="M0 {y-10}H900V{y+60}H0Z"/>'
    n=int(18/k)
    for j in range(n+1):
        x=j*900/n+(i%2)*20*k;s+=f'<path stroke="#5a3b2a" stroke-width="{f(4*k)}" d="M{f(x)} {f(y+18*k)}V{f(y-8*k)}"/><path fill="{["#4b5626",VO][(i+j)%2]}" d="M{f(x-23*k)} {f(y+2*k)}q-2 {f(-17*k)} {f(12*k)} {f(-19*k)}q{f(12*k)} {f(-12*k)} {f(23*k)} {f(1*k)}q{f(14*k)} {f(4*k)} {f(9*k)} {f(18*k)}Z"/>'
        for a,b in((-7,3),(0,3),(-3.5,9)): s+=f'<circle cx="{f(x+a*k)}" cy="{f(y+b*k)}" r="{f(4*k)}" fill="#8c1733"/>'
save('finca',900,640,s,'preserveAspectRatio="xMidYMid slice"')

# Mesa: cubiertos cruzados y copas
def glass(x,y,wine): return f'<g transform="translate({x} {y})"><path fill="#fff" opacity=".28" d="M-34-150H34C38-92 26-62 0-60C-26-62-38-92-34-150Z"/><path fill="{wine}" d="M-36-116H36C34-82 22-62 0-60C-22-62-34-82-36-116Z"/><path fill="none" stroke="{D}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" d="M-34-150H34C38-92 26-62 0-60C-26-62-38-92-34-150ZM0-60V0M-26 2Q0-8 26 2"/></g>'
fork=f'<g fill="{P}"><path d="M-17-150h7v46h6.500v-46h7v46h6.500v-46h7v56q0 20-12 24L6 110q0 12-6 12t-6-12L-5-70q-12-4-12-24Z"/></g>'
knife=f'<path fill="{P}" d="M-6 110L-5-20H-10V-150Q14-140 12-60L6-20V110q0 12-6 12t-6-12Z"/>'
s=f'<g transform="translate(200 170) rotate(-34)">{fork}</g><g transform="translate(200 170) rotate(34)">{knife}</g>'
save('cubiertos',400,310,s)
save('brindis',260,200,f'<g transform="rotate(12 80 180)">{glass(84,180,"#e36a7f")}</g><g transform="rotate(-12 180 180)">{glass(176,180,OC)}</g>'+f'<g stroke="{OC}" stroke-width="4" stroke-linecap="round"><path d="M130 22V4M112 26L102 12M148 26L158 12"/></g>')
# Autobús
s=f'<path fill="{D}" opacity=".18" d="M30 262H620V276H30Z"/><path fill="{R}" d="M50 250V84Q50 50 86 50H548Q588 50 598 96L612 178V250Z"/><path fill="{D}" opacity=".45" d="M50 250V212H612V250Z"/><path fill="{P}" d="M50 176H611L612 186H50Z"/>'
for i in range(5): s+=f'<rect x="{78+i*82}" y="76" width="70" height="76" rx="10" fill="#f9e3d2"/><path fill="#fff" opacity=".7" d="M{86+i*82} 140L{118+i*82} 80h14L{100+i*82} 146Z"/>'
s+=f'<path fill="#f9e3d2" d="M500 76H548Q566 78 572 104L582 152H500Z"/><path stroke="{D}" stroke-width="3" d="M490 60V244" fill="none"/><circle cx="598" cy="214" r="9" fill="{OC}"/>'
for x in(154,506): s+=f'<circle cx="{x}" cy="250" r="34" fill="{T}"/><circle cx="{x}" cy="250" r="15" fill="{B}"/>'
s+=f'<path fill="{P}" d="M262 214c-9-12-26-4-20 9 4 8 20 18 20 18s16-10 20-18c6-13-11-21-20-9Z"/>'
s+=f'<path d="M50 74C20 90 14 118 4 128M50 100C28 112 24 140 10 154" fill="none" stroke="{P}" stroke-width="4" stroke-linecap="round"/>'
save('autobus',640,290,s)
# Favicon y papel
save('icono',100,100,pome(50,40,34,0))
r=random.Random(1);im=Image.new('L',(240,240))
rows=[r.gauss(0,1.5) for _ in range(240)];cols=[r.gauss(0,1.5) for _ in range(240)]
im.putdata([int(max(0,min(255,244+rows[i//240]+cols[i%240]+r.gauss(0,1.900)))) for i in range(57600)])
Image.merge('RGB',(im,im.point(lambda v:v-2),im.point(lambda v:v-6))).save(f'{O}/papel.png',optimize=True)
